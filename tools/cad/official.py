"""Build guide models made from VEX Robotics' own STEP parts, used with permission (the teacher, Dec 25, 2026). Credit VEX on every page that shows them.
The STEP files are NOT in this repo and must never be added: keep them in a folder and set VEXCAD. Only drawing data goes to docs/models/g*.json.
Every part is turned so its own z axis is the way it slides on. Units are inches. Run: python3 official.py [names]"""
import os,json,math,sys,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build123d import *; import fast_simplification as fs
from parts import plate
RAW=os.environ.get('VEXCAD','/home/claude/vexcad/raw')+'/'; OUT=os.path.dirname(os.path.abspath(__file__))+'/../../docs/models/'
ST,BK,ZN,RD,GN='#AEB6C0','#23262B','#D5DAE0','#D3202E','#1F6B4A'
I3=lambda x,y,z:(x,y,z)
Yz=lambda x,y,z:(x,-z,y)
# name: (label, colour, triangles to keep, map to our axes, only these solids)
N={'bear':('Low profile bearing flat',BK,2600,Yz),'ret':('Standoff retainer with bearing flat',BK,3200,Yz),'ret1':('Standoff retainer, 1 post',BK,2600,Yz),'ret4':('Standoff retainer, 4 post',BK,3000,Yz),
'fb':('Bearing flat',BK,0,lambda x,y,z:(y-1.04,-(z+.5),3.503-x)),
's1':('Star screw, 1 inch',ZN,1100,Yz),'s12':('Star screw, 1/2 inch',ZN,1100,Yz),'s38':('Star screw, 3/8 inch',ZN,1100,Yz),'s14':('Star screw, 1/4 inch',ZN,1100,Yz),
'nut':('Low profile nut',ZN,0,lambda x,y,z:(x,-z,y+.094)),'keps':('Keps nut',ZN,900,lambda x,y,z:(x+.613,y-.123,z+.02)),
'sh3':('Drive shaft, 3 inch',ZN,0,I3),'sh4':('Drive shaft, 4 inch',ZN,0,I3),'sh12':('Drive shaft, 12 inch',ZN,0,I3),
'col':('Rubber shaft collar',BK,0,lambda x,y,z:(x,-z,y+.125)),'sp':('Click-on spacer, 1/8 inch',BK,0,Yz),'sp25':('Click-on spacer, 1/4 inch',BK,0,Yz),
'g60':('60-tooth gear',RD,15000,I3),'g48':('48-tooth gear',RD,12000,I3),'ad':('Shaft adapter',ZN,0,I3),'cr':('Hand crank',GN,3600,lambda x,y,z:(x,-z,y+.15)),
'm5':('Smart Motor (5.5W)',BK,0,lambda x,y,z:(-x,-(z+.376),-(y+1.58))),'m11':('Smart Motor (11W)',BK,12000,lambda x,y,z:(-y,x-.5,z-1.768)),
'tire':('Balloon tire, 2.75 inch','#4A4F57',0,lambda x,y,z:(x,y,z-.375)),'gus':('90-degree bent gusset',ST,0,I3),
'bb':('Bumper switch',BK,3500,lambda x,y,z:(x,-z,y+.141)),'br':('Bumper switch',RD,3500,lambda x,y,z:(x,-z,y+.141)),'bt':('Bumper switch',BK,3500,lambda x,y,z:(x,-z,y+.141)),
'p25':('Steel plate, 5 × 25',ST,0,lambda x,y,z:(z+6.25,x-1.25,y)),'p15':('Steel plate, 5 × 15',ST,0,lambda x,y,z:(z+3.75,x-1.25,y)),'ang':('Angle gusset',ST,0,lambda x,y,z:(x-.5,y,z)),'win':('Winch bracket',ST,0,I3),
'ua':('Universal joint',ZN,3000,lambda x,y,z:(x,y,z+.546)),'ub':('Universal joint',ZN,3000,lambda x,y,z:(x,y,z+.546)),'uc':('Universal joint','#8A93A0',800,lambda x,y,z:(x,y,z+.546)),
'b16':('16-tooth bevel gear',GN,5000,I3),'b32':('32-tooth bevel gear',GN,6000,I3),'cam':('Drop-off cam',GN,8000,I3),'fol':('Cam follower',GN,7000,I3)}
FILE={'bb':'bump','br':'bump','bt':'bump','ua':'uj','ub':'uj','uc':'uj','win':'w1'}
bz=lambda s:[v/25.4 for v in(*s.bounding_box().min,*s.bounding_box().max)]
PICK={'bb':lambda b:b[3]>.9 or(b[0]>-1 and b[4]<.25),'br':lambda b:b[0]>-1 and .4<b[4]<.6,'bt':lambda b:b[0]>-1 and b[4]>.7,
 'ua':lambda b:b[5]>-.05 or(-.3<b[2]),'ub':lambda b:b[2]<-1,'uc':lambda b:-.65<b[2]<-.4 and b[5]<-.4}
# parts VEX doesn't post, drawn by us
def grid(nx,ny,both=True):
    p=[((i-(nx-1)/2)*.5,(j-(ny-1)/2)*.5) for i in range(nx) for j in range(ny)]+([((i-(nx-2)/2)*.5,(j-(ny-2)/2)*.5) for i in range(nx-1) for j in range(ny-1)] if both else []); return extrude(Sketch()+[Pos(*q)*Rectangle(.182,.182) for q in p],.2,both=True)
def hub(): # EXP wheel hub: square hole for the shaft adapter, spokes, open rim. The inner face is z=+.47
    rim=extrude(Circle(.955)-Circle(.85),.47,both=True)+Pos(0,0,.42)*extrude(Circle(1.0)-Circle(.85),.05)+Pos(0,0,-.47)*extrude(Circle(1.0)-Circle(.85),.05); s=Sketch()
    for i in range(12): s+=Rot(0,0,30*i)*Pos(.56,0)*Rectangle(.66,.06)
    for i in range(4): s+=Rot(0,0,90*i+45)*Pos(.45,0)*(Circle(.14)-Circle(.08))
    return rim+Pos(0,0,.12)*extrude(s,.12,both=True)+Pos(0,0,-.03)*extrude(Circle(.24),.5)-Box(.252,.252,3)
def bracket(): # floor z 0 to .0625, long way along y; sides go up
    f=Pos(0,0,.03)*Box(2.95,3.0,.06)-grid(5,6); s=Box(.06,3.0,.86); h=Rot(0,90,0)*extrude(Sketch()+[Pos(-.12,(i-2.5)*.5)*Rectangle(.182,.182) for i in range(6)]+[Pos(.18,(i-2)*.5)*Rectangle(.182,.182) for i in range(5)],.2,both=True)
    return f+Pos(-1.505,0,.43)*(s-h)+Pos(1.505,0,.43)*(s-h)
def brainb(): # z 0 is the bottom, long way along y, buttons at +y
    b=chamfer((Pos(0,0,.45)*Box(2.88,4.3,.9)).edges().group_by(Axis.Z)[0],.12)+chamfer(chamfer((Pos(0,0,1.02)*Box(3.3,4.4,.72)).edges().group_by(Axis.Z)[-1],.16).edges().group_by(Axis.Z)[0],.14)
    b-=Pos(0,1.1,.36)*Box(2.3,4.3,.56); b-=Pos(.0,-.25,0)*Box(1.0,1.0,.42)
    for x in(-1.6,1.6):
        for k in range(5): b-=Pos(x,-1.45+k*.42,1.1)*Box(.22,.3,.3)
        for y in(-1.25,1.25): b-=Pos(x*.8,y,.28)*Box(.2,.3,.6)
    return b
def braint():
    t=chamfer((Pos(0,0,1.42)*Box(2.6,4.0,.09)).edges().group_by(Axis.Z)[-1],.05)-Pos(0,-.35,1.45)*Box(1.5,1.75,.1)
    for k in range(8): t-=Pos(1.0-k*.285,-1.6,1.45)*Box(.14,.42,.1)
    return t
def brains(): return Pos(0,-.35,1.41)*Box(1.48,1.73,.05)
def brainbtn():
    s=Sketch()
    for x,y in((-.26,.95),(.26,.95),(-.26,1.42),(.26,1.42)): s+=Pos(x,y)*RectangleRounded(.36,.34,.06)
    return Pos(0,0,1.44)*extrude(s,.07)
def battery(): return chamfer(Box(2.2,4.3,.5).edges(),.05)+Pos(0,-2.2,0)*Box(1.0,.25,.25)
def tube(p,r): l=Spline(*p); return sweep(Plane(l@0,z_dir=l%0)*Circle(r),path=l)
def fbrk(): # follower bracket: back face z=0, the follower runs along y in front of it
    p=extrude(RectangleRounded(2.45,1.45,.12),.1)-extrude(Sketch()+[Pos(x,y)*Circle(.085) for x in(-1,1) for y in(-.5,.5)],.5)
    return p+Pos(-.32,0,.35)*Box(.1,1.45,.54)+Pos(.32,0,.35)*Box(.1,1.45,.54)+Pos(-.26,0,.655)*Box(.22,1.45,.07)+Pos(.26,0,.655)*Box(.22,1.45,.07)
OWN={'plate16':('Flat plate, 4 × 16',ST,lambda:plate(16,4)),'hub':('Wheel hub',BK,hub),'bmt':('Brain mounting bracket',ST,bracket),'brb':('EXP Brain',BK,brainb),'brt':('EXP Brain','#6B717B',braint),'brs':('EXP Brain','#101826',brains),'brn':('EXP Brain',BK,brainbtn),'bat':('EXP Battery','#2E333A',battery),
'p5':('Steel plate, 5 × 5',ST,lambda:Pos(0,0,.023)*(Box(2.5,2.5,.046)-grid(5,5))),'fbk':('Follower mounting bracket','#5A626D',fbrk),'sp46':('Plastic spacer, 4.6 mm',BK,lambda:Pos(0,0,-.0905)*extrude(Circle(.19)-Circle(.09),.181)),'ins':('Drop-off cam',BK,lambda:Box(.25,.25,.6)-Box(.128,.128,1))}
CACHE={}
def mesh(k,less=1):
    if (k,less) in CACHE: return CACHE[k,less]
    if k in OWN: v,t=OWN[k][2]().tessellate(.008,.35); r=[[p.X,p.Y,p.Z] for p in v],[list(x) for x in t]
    else:
        _,_,target,mp=N[k]; S=import_step(RAW+FILE.get(k,k)+'.step'); L=S.solids() or [S]; L=[s for s in L if k not in PICK or PICK[k](bz(s))]; V=[];T=[]; assert L,k
        for s in L:
            v,t=s.tessellate(.15 if k in('m11','bb','br','bt') else .12,.45); a=np.array([mp(p.X/25.4,p.Y/25.4,p.Z/25.4) for p in v]); u,ix=np.unique(np.round(a,4),axis=0,return_inverse=True); f=ix.reshape(-1)[np.array(t)]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]; T.append(f+sum(map(len,V))); V.append(u)
        V=np.vstack(V); T=np.vstack(T); target=int(target*less)
        if target and len(T)>target: V,T=fs.simplify(V.astype('float32'),T.astype('int32'),target_count=target,agg=3)
        r=V.tolist(),T.tolist()
    CACHE[k,less]=r; return r
class Model:
    def __init__(s,name): s.n=name; s.I=[]; s.G={}; s.own={}; s.x={}
    def group(s,k,o,a=(0,0,1),r=1.0,**kw): s.G[k]=dict(o=list(o),a=list(a),r=r,**kw)
    def add(s,tag,p,loc,g=None,**k):
        t=loc.wrapped.Transformation(); assert tag not in [i['tag'] for i in s.I],tag
        s.I.append(dict(tag=tag,p=p,g=g,t=[round(t.Value(r,c),5) for r in(1,2,3) for c in(1,2,3,4)],**k)); return s.I[-1]
    def part(s,k,shape,color,label): s.own[k]=(shape,color,label)
    def write(s,less=1,view=None):
        P={}
        for i in s.I:
            k=i['p']
            if k in P: continue
            if k in s.own: v,t=s.own[k][0].tessellate(.01,.5); V,T=[[q.X,q.Y,q.Z] for q in v],[list(x) for x in t]; lab,col=s.own[k][2],s.own[k][1]
            else: (V,T),(lab,col)=mesh(k,less if k in('g60','g48') else 1),(OWN[k] if k in OWN else N[k])[:2]
            P[k]=dict(n=lab,c=col,v=[round(q,3) for p in V for q in p],i=[q for x in T for q in x])
        f=OUT+s.n+'.json'; json.dump(dict(parts=P,items=s.I,groups=s.G,edge=34,**s.x,**(dict(view=view) if view else {})),open(f,'w'),separators=(',',':')); print(s.n,len(s.I),'items',os.path.getsize(f)//1024,'KB',flush=True)
# ---- 1.1 to 1.4: the gear train robot. x right, y up, z toward the front of the plate
M=(.25,.25);R=(2.5,0);L=(-2.0,0);F=.03125; B=F+.25; ZG=B+.125+.25; BACK=Rot(0,180,0)
def rz(c): # turns a 48-tooth gear so its teeth sit between the 60-tooth gear's teeth
    a=math.degrees(math.atan2(c[1]-M[1],c[0]-M[0])); f=((a+3)/6)%1; return (a+180+3.75-7.5*(.5-f))%7.5
def train(m):
    """tags: plate; m_/l_/r_ + b (bearing) s1 s2 n1 n2 ret sh cb (back collar) sp g ad cf (front collar); m_rs m_rn; cr crc"""
    m.group('m',(*M,0)); m.group('l',(*L,0),r=-1.25); m.group('r',(*R,0),r=-1.25); a=m.add
    a('plate','plate16',Pos(0,0,0)); a('m_b','bear',Pos(M[0],M[1]-.5,F)*Rot(0,0,90))
    for n,y in((1,-.25),(2,-.75)): a(f'm_s{n}','s1',Pos(M[0],y,B)); a(f'm_n{n}','nut',Pos(M[0],y,-F)*BACK)
    a('m_ret','ret',Pos(M[0]-.75,M[1],-F)); a('m_rs','s38',Pos(M[0]-.5,M[1],F)); a('m_rn','nut',Pos(M[0]-.5,M[1],-F-.06)*BACK)
    def axle(k,c,sh,back,L_,gr,r=0):
        q=lambda z:Pos(*c,z)*Rot(0,0,r)
        a(k+'_sh',sh,q(back+L_/2),k); a(k+'_cb','col',q(-F-.498),k); a(k+'_sp','sp',q(B+.0625)*Rot(0,0,180-r),k); a(k+'_g',gr,q(ZG),k); a(k+'_ad','ad',q(ZG),k); a(k+'_cf','col',q(ZG+.25),k)
    axle('m',M,'sh3',-1.155,3,'g60'); zc=ZG+.5
    for t,p,z in(('cr','cr',zc),('crc','col',zc+.3)): a(t,p,Pos(*M,z)*Rot(0,0,90),'m')
    for k,c,s in(('l',L,1),('r',R,-1)):
        a(k+'_b','bear',Pos(*c,F)); a(k+'_ret','ret',Pos(c[0]-.75,c[1],-F) if s<0 else Pos(c[0]+.75,c[1],-F)*Rot(0,0,180))
        for n,d in((1,-.5),(2,.5)): a(f'{k}_s{n}','s1',Pos(c[0]+d,c[1],B)); a(f'{k}_n{n}','nut',Pos(c[0]+d,c[1],-F-(.06 if d==.5*s else 0))*BACK)
    axle('l',L,'sh4',-1.779,3.93,'g48',rz(L)); axle('r',R,'sh4',-1.779,3.93,'g48',rz(R))
def drop(m,*tags): m.I=[i for i in m.I if i['tag'] not in tags]
def g1_1():
    m=Model('g1-1'); train(m)
    # the 1.1 page's older viewer also reads this file: s = step, e = how far the part slides out, t2 = crank on the end gear
    S=dict(plate=(1,0),m_b=(1,.55),m_s1=(1,1.2),m_s2=(1,1.2),m_n1=(1,-.7),m_n2=(1,-.7),m_ret=(2,-.55),m_rs=(2,.7),m_rn=(2,-1.05),cr=(4,.8),crc=(4,2.0))
    for i in m.I:
        t=i['tag']; k=t[2:]; st,e=S.get(t) or (dict(sh=(6,-1.8),cb=(6,-2.9),sp=(6,0),g=(6,.95),ad=(6,1.65),cf=(6,2.15)).get(k) or (5,.55 if k=='b' else -.55 if k=='ret' else 1.2 if k[0]=='s' else -.7)); 
        if t[:2]=='m_' and st==6: st=3
        i.update(s=st,e=[0,.8 if k=='sp' else 0,e])
        if t in('cr','crc'): v=(Pos(*R,i['t'][11])*Rot(0,0,rz(R)+90)).wrapped.Transformation(); i.update(mv=1,t2=[round(v.Value(r,c),5) for r in(1,2,3) for c in(1,2,3,4)])
    m.x['alt']=dict(g='r',k=-.8); m.write(view=dict(c=[.2,.1,.3],r=4.4,d=[-7.5,5.2,14]))
def g1_2(): m=Model('g1-2'); train(m); m.add('motor','m5',Pos(*M,-F)); m.write()
def robot(m):
    train(m); drop(m,'cr','crc','m_n1','m_n2'); m.add('motor','m5',Pos(*M,-F)); a=m.add; zb=-F-.498
    for k,c in(('l',L),('r',R)):
        q=lambda z:Pos(*c,z)*Rot(0,0,rz(c)); a(k+'b_sp','sp25',Pos(*c,zb-.125),k)
        for s,z0 in((-1,zb-.25),(1,ZG+.5)):
            t=k+('b' if s<0 else 'f'); w=q(z0+s*.47)*(Rot(0,0,0) if s<0 else BACK); a(t+'_t','tire',w,k); a(t+'_h','hub',w,k); a(t+'_ad','ad',q(z0+s*.248),k); a(t+'_c','col',q(z0+s*.496)*(BACK if s<0 else Rot(0,0,0)),k)
    P=(3.25,.944); a('gus','gus',Pos(*P,F)*Rot(0,0,90)); a('gus_s','s38',Pos(3.25,.75,F+.0625)); a('gus_r','ret1',Pos(3.5,.75,-F)*Rot(0,0,180)); a('gus_n','nut',Pos(3.25,.75,-F-.06)*BACK)
    Y=P[1]+.756; X=3.5; Z=F-.638+.25; UP=Rot(-90,0,0) # part z goes up, part y goes back
    a('bmt','bmt',Pos(X,Y,Z)*UP)
    for n,x in((1,3.0),(2,3.5)): a(f'bm_s{n}','s14',Pos(x,Y-.0625,F-.638)*Rot(90,0,0)); a(f'bm_n{n}','nut',Pos(x,Y+.06,F-.638)*UP)
    T=Pos(X,Y+.06,Z)*UP*Rot(0,0,180) # buttons toward the front of the plate
    for t in('brb','brt','brs','brn'): a(t,t,T)
    for n,(sx,z) in enumerate(((-1,-1.25),(-1,1.25),(1,-1.25),(1,1.25)),1): a(f'br_n{n}','nut',Pos(X+sx*1.42,Y+.55,Z+z)*Rot(0,-90*sx,0)); a(f'br_s{n}','s14',Pos(X+sx*1.535,Y+.55,Z+z)*Rot(0,90*sx,0))
    a('bat','bat',Pos(X,Y+.06+.36,Z)*UP)
    yb=Y+1.18; m.part('cab',tube([(M[0],1.0,-F-2.0),(M[0]+.05,1.6,-2.2),(1.6,2.55,-3.3),(4.2,2.95,-3.35),(5.6,yb+.05,-2.5),(X+1.62,yb,Z-1.45)],.075),'#2B2F36','Smart Cable'); a('cab','cab',Pos(0,0,0))
    return X,Y,Z
def g1_3(): m=Model('g1-3'); robot(m); m.write(.6)
def g1_4():
    m=Model('g1-4'); X,Y,Z=robot(m); a=m.add; px,py=3.944,-.25; a('g2','gus',Pos(px,py,-F)*Rot(180,0,0)); xo=px+.756; zs=-F+1.138; W=Pos(xo,py,zs-.75)*Rot(0,90,0)*Rot(0,0,0)
    # the bumper's long way runs along z, its button points out along x
    W=Plane((xo,py,zs-.75),x_dir=(0,0,1),z_dir=(1,0,0)).location
    for t in('bb','br','bt'): a(t,t,W)
    for n,y in((1,.25),(2,-.25)): a(f'b_s{n}','s1',Pos(xo+.18,py+y,zs)*Rot(0,90,0)); a(f'b_n{n}','nut',Pos(px+.694,py+y,zs)*Rot(0,-90,0))
    a('g2_r','ret4',Pos(3.5,-.5,F)*Rot(180,0,0)); a('g2_n','nut',Pos(3.5,-.5,F+.06)); a('g2_s','s1',Pos(3.5,-.5,-F-.0625)*BACK)
    yt=Y+.06+1.46; m.part('wire',tube([(xo+.26,py,zs-1.1),(xo+.3,py-.15,-1.6),(xo+.5,.3,-3.0),(xo+.45,2.2,-3.3),(X+1.0,yt+.55,Z-2.35),(X+1.0,yt,Z-1.6)],.055),'#B3202A','Bumper cable'); a('wire','wire',Pos(0,0,0)); m.write(.6)
# ---- 1.7: x along the top plate, y up, z along the bottom plate
def g1_7():
    m=Model('g1-7'); a=m.add; H=1.5; z1=-3.0; J1=(-.70,z1); n=3.93+.5; dx=math.sqrt(n*n-z1*z1); J2=(J1[0]-dx,0); d=(dx/n,-z1/n); be=math.atan2(-z1,dx); FL=Rot(-90,0,0)
    m.group('i',(0,H,z1),(1,0,0)); m.group('o',(0,H,0),(1,0,0)); m.group('u',(J1[0],H,z1),(d[0],0,-d[1]),1,uj=math.cos(be))
    a('p1','p25',FL); a('p2','p25',Pos(0,-.046,0)*Rot(0,90,0)*FL)
    def flat(t,x,z,y,low): # a bearing flat lying down, two screws from below, two keps nuts
        a(t+'_b','fb',Pos(x,y,z)*FL*Rot(0,0,90))
        for k,q in((1,-.5),(2,.5)): a(f'{t}_s{k}','s1',Pos(x,low,z+q)*Rot(90,0,0)); a(f'{t}_n{k}','keps',Pos(x,y+.25,z+q)*FL)
    flat('c',0,0,.046,-.046)
    def stand(t,xs,z,y0,s,low): # s=+1: the base points to +x
        a(t+'_g','ang',Pos(xs,y0,z)*(Rot(0,180,0) if s>0 else Rot(0,0,0)))
        o=xs; inn=xs+s*.031 # outer face, base side face
        a(t+'_v1','fb',Pos(o,H-.5,z)*Rot(0,-90*s,0)*Rot(0,0,90)); a(t+'_v2','fb',Pos(inn,H-.5,z)*Rot(0,90*s,0)*Rot(0,0,90))
        for k,y in((1,H-.5),(2,H-1)): a(f'{t}_vs{k}','s1',Pos(inn+s*.25,y,z)*Rot(0,90*s,0)); a(f'{t}_vn{k}','keps',Pos(o-s*.25,y,z)*Rot(0,-90*s,0))
        flat(t,xs+s*.275,z,y0+.031,low)
    stand('a',.225,z1,0,1,-.046); stand('b',-5.225,0,.046,-1,0)
    AX=Rot(0,90,0); L=3.93/2
    a('i_sh','sh4',Pos(J1[0]+.25+L,H,z1)*AX,'i'); a('i_u','ua',Pos(J1[0],H,z1)*AX,'i')
    al=math.degrees(math.atan2(-d[0],d[1])); U=lambda q:Pos(J1[0]-d[0]*q,H,z1+d[1]*q)*Rot(0,al,0) # part z points from J1 to J2
    a('i_u2','ub',U(0)*BACK,'u'); a('i_uc','uc',U(0)*BACK,'u'); a('u_sh','sh4',U(n/2),'u'); a('u_u','ub',U(n),'u'); a('u_uc','uc',U(n),'u')
    a('o_u','ua',Pos(J2[0],H,0)*Rot(0,-90,0),'o'); a('o_sh','sh4',Pos(J2[0]-.25-L,H,0)*AX,'o'); a('o_c','col',Pos(-4.93,H,0)*AX,'o')
    a('o_c1','col',Pos(-6.62,H,0)*AX,'o'); C=Pos(-6.93,H,0)*Rot(0,-90,0)*Rot(0,0,0); a('cam','cam',C,'o'); a('ins','ins',C,'o'); a('o_c2','col',Pos(-7.48,H,0)*AX,'o')
    a('i_c1','col',Pos(1.35,H,z1)*AX,'i'); a('cr','cr',Pos(1.6,H,z1)*AX*Rot(0,0,180),'i'); a('i_c2','col',Pos(1.9,H,z1)*AX,'i'); m.write()
# ---- 1.8: the bracket is upside down. x across, y up
def g1_8():
    m=Model('g1-8'); a=m.add; T=1.247; m.group('h',(0,0,0),(1,0,0)); m.group('v',(0,0,0),(0,1,0),2); UP=Rot(-90,0,0); DN=Rot(90,0,0); AX=Rot(0,90,0); AN=Rot(0,-90,0)
    a('win','win',Pos(0,T,0)*DN); a('t_b','fb',Pos(0,T,0)*UP); a('t_b2','fb',Pos(0,T-.056,0)*DN)
    for k,x in((1,-.5),(2,.5)): a(f't_s{k}','s1',Pos(x,T-.306,0)*DN); a(f't_n{k}','keps',Pos(x,T+.25,0)*UP)
    Q=Rot(0,0,90); a('l_b','fb',Pos(-1.199,0,0)*AX*Rot(0,0,0)); a('r_b','fb',Pos(1.199,0,0)*AN)
    for k,z in((1,-.5),(2,.5)): a(f'l_s{k}','s1',Pos(-.949,0,z)*AX); a(f'l_n{k}','keps',Pos(-1.255,0,z)*AN); a(f'r_s{k}','s1',Pos(1.255,0,z)*AX); a(f'r_n{k}','keps',Pos(.949,0,z)*AN)
    a('v_sh','sh12',Pos(0,6.1,0)*UP,'v'); a('v_c1','col',Pos(0,T+.26,0)*UP,'v'); a('b16','b16',Pos(0,.64,0)*UP*Rot(0,0,11.25),'v'); a('v_c2','col',Pos(0,.15,0)*UP,'v')
    a('h_sh','sh12',Pos(-1,0,0)*AX,'h'); a('h_c1','col',Pos(.69,0,0)*AX,'h'); a('b32','b32',Pos(-.375,0,0)*AN,'h'); a('h_c2','col',Pos(-.785,0,0)*AX,'h'); a('h_sp','sp46',Pos(-.86,0,0)*AX,'h')
    a('h_c3','col',Pos(-3.0,0,0)*AX,'h'); a('cr','cr',Pos(-3.0,0,0)*AN,'h'); a('h_c4','col',Pos(-3.55,0,0)*AX,'h'); m.write()
# ---- 2.3: x across, y up, z toward the front
def lift(V,rw=.25,n=72): # height of the roller's centre above the shaft for each turn of the cam
    P=np.array([[p[0],p[1]] for p in V]); out=[]
    for k in range(n):
        t=2*math.pi*k/n; c,s=math.cos(t),math.sin(t); x=P[:,0]*c-P[:,1]*s; y=P[:,0]*s+P[:,1]*c; q=(abs(x)<rw)&(y>0); out.append(float((y[q]+np.sqrt(rw*rw-x[q]**2)).max()))
    return out
def g2_3():
    m=Model('g2-3'); a=m.add; H=2.747; FR=Rot(0,0,0); BA=BACK; W=Plane((0,0,0),x_dir=(0,0,1),z_dir=(0,1,0)).location; V=Rot(0,0,90)
    a('win','win',W); a('p15','p15',Pos(0,3.747,-1.301)*V)
    a('k_b','fb',Pos(0,.747,-1.301)*BA)
    for k,x in((1,-.5),(2,.5)): a(f'k_s{k}','s1',Pos(x,.747,-1.199)); a(f'k_n{k}','keps',Pos(x,.747,-1.551)*BA)
    a('p5','p5',Pos(0,1.747,1.153)); a('f_b','fb',Pos(0,.747,1.255))
    for k,x in((1,-.5),(2,.5)): a(f'f_s{k}','s1',Pos(x,.747,1.153)*BA); a(f'f_n{k}','keps',Pos(x,.747,1.505))
    a('o_b','fb',Pos(.5,H,1.199)); a('n_b','fb',Pos(-.5,H,1.153)*BA)
    for k,x in((1,.5),(2,1.0)): a(f'o_s{k}','s12',Pos(x,H,1.153)*BA); a(f'o_n{k}','keps',Pos(x,H,1.449)); a(f'n_s{k}','s12',Pos(-x,H,1.199)); a(f'n_n{k}','keps',Pos(-x,H,.903)*BA)
    a('m_b','fb',Pos(0,H-.5,-1.301)*BA*V); a('motor','m11',Pos(0,H,-1.551)); a('m_s1','s1',Pos(0,H-.5,-1.255)); a('m_s2','s1',Pos(0,H-1,-1.199))
    zb=-1.255; a('fbk','fbk',Pos(0,6.747,zb+.181))
    for k,(x,y) in enumerate(((-1,7.247),(1,7.247),(-1,6.247),(1,6.247)),1): a(f'b_sp{k}','sp46',Pos(x,y,zb+.0905)); a(f'b_s{k}','s1',Pos(x,y,zb+.281)); a(f'b_n{k}','keps',Pos(x,y,-1.301)*BA)
    zf=zb+.281+.262; lf=lift(mesh('cam')[0]); m.group('c',(0,H,0),(0,0,1),1); m.group('f',(0,0,0),(0,1,0),0,lift=[round(x-lf[0],3) for x in lf])
    a('fol','fol',Pos(0,H+lf[0]+2.35,zf)*Rot(0,90,0) if 0 else Pos(0,H+lf[0]+2.35,zf),'f')
    a('c_sh','sh4',Pos(0,H,-2.45+3.93/2),'c'); a('c_sp','sp46',Pos(0,H,zf-.3-.0905),'c'); a('cam','cam',Pos(0,H,zf),'c'); a('ins','ins',Pos(0,H,zf),'c'); a('c_c1','col',Pos(0,H,zf+.3),'c'); a('c_c2','col',Pos(0,H,.64),'c'); a('c_c3','col',Pos(0,H,-1.80),'c'); m.write()
    print('lift',[round(x,2) for x in lf][::6])
if __name__=='__main__':
    for k in sys.argv[1:] or ['g1_1','g1_2','g1_3','g1_4','g1_7','g1_8','g2_3']: globals()[k]()
