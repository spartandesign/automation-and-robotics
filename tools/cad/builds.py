"""All builds. Order follows the guides in myPLTW (1.1 to 1.4, 1.7, 1.8). 2.3 and 2.4 are our own examples. Run: python3 builds.py [names]"""
from asm import *
M=(.25,.25); R=(2.5,0); L=(-2.0,0); F=.032; Zg=F+.19+.125+.25
def ph(c): f=math.degrees(math.atan2(c[1]-M[1],c[0]-M[0])); return f+180+3.75+f*1.25
def axle(a,c,sh,z0,L0,gr,step,g,rz=0,k=.55):
    r=Rot(0,0,rz); p=lambda z:Pos(*c,z)*r
    a.add(sh,p(z0+L0/2),step,(0,0,-3.2*k),g); a.add('col',p(-.62),step,(0,0,-5.2*k),g); a.add('sp',p(F+.19),step,(0,0,.7*k),g); a.add(gr,p(Zg),step,(0,0,1.7*k),g); a.add('ad',p(Zg),step,(0,0,3*k),g); a.add('col',p(Zg+.25),step,(0,0,3.9*k),g)
def train(a,st,crank=True,back=True):
    """st: six step numbers"""
    a.group('m',(*M,0),(0,0,1)); a.group('l',(*L,0),(0,0,1),-1.25); a.group('r',(*R,0),(0,0,1),-1.25)
    a.add('plate16',Pos(0,0,0),st[0]); a.add('bear',Pos(M[0],M[1]-.5,F)*Rot(0,0,90),st[0],(0,0,.55))
    for y in(-.25,-.75): a.screwset('s1',M[0],y,F+.19,-F,st[0])
    if back: a.add('ret',Pos(*M,-F)*Rot(0,180,180),st[1],(0,0,-.55)); a.add('s38',Pos(M[0]-.5,M[1],F),st[1],(0,0,.7)); a.add('nut',Pos(M[0]-.5,M[1],-F-.24),st[1],(0,0,-1.05))
    axle(a,M,'sh3',-1.2,3,'g60',st[2],'m')
    if crank:
        for p,z,e in(('cr',1.14,.8),('col',1.43,2.0)):
            i=a.add(p,Pos(*M,z),st[3],(0,0,e),'m'); T=(Pos(*R,z)*Rot(0,0,ph(R)-90)).wrapped.Transformation(); i['mv']=1; i['t2']=[round(T.Value(r,c),5) for r in(1,2,3) for c in(1,2,3,4)]
        a.extra['alt']=dict(g='r',k=-.8)
    for c in(L,R):
        a.add('bear',Pos(*c,F),st[4],(0,0,.55))
        for d in(-.5,.5): a.screwset('s1',c[0]+d,c[1],F+.19,-F,st[4])
    axle(a,L,'sh4',-1.9,4,'g48',st[5],'l',ph(L)); axle(a,R,'sh4',-1.9,4,'g48',st[5],'r',ph(R))
def withmotor(a,base,st):
    train(a,[base]*6,crank=False); nomo(a); a.add('motor',Pos(*M,-F),st,(0,0,-2.4))
def nomo(a,step=0): # the motor takes the place of two nuts and the back collar on the middle shaft
    for i in list(a.items):
        q=i['loc'].position; near=abs(q.X-M[0])<.01
        if near and ((i['p']=='nut' and q.Y<0) or (i['p']=='col' and q.Z<0)):
            if step: i.update(out=step,e=[0,0,-1.8 if i['p']=='nut' else -3.0]); i['s']=1
            else: a.items.remove(i)
def a1_1(): a=Asm('a1-1','gear-train'); train(a,[1,2,3,4,5,6]); a.write(dict(c=[.2,0,.3],r=4.3,d=[-7.5,5.2,14]))
def a1_2():
    a=Asm('a1-2','motor-gear-train'); train(a,[1]*6); nomo(a,2)
    for i in a.items: # the crank comes off first
        if i.pop('mv',0): i.pop('t2'); i.update(out=2,e=[0,0,i['e'][2]*2.2]); i['s']=1
    a.extra.pop('alt'); a.extra['base']=1
    for i in a.items:
        if i['p']=='g60' or (i['g']=='m' and i['p'] in('ad','col') and i['loc'].position.Z>0 and 'out' not in i): i['off']=3; i['e2']=[0,0,{'g60':1.6,'ad':2.4,'col':3.1}[i['p']]]
    a.add('motor',Pos(*M,-F),3,(0,0,-2.4)); a.write(dict(c=[.2,.2,0],r=4.4,d=[-8,6,12]))
def bot(a,b,w1,w2,gus,mt,br,ba,ca):
    withmotor(a,b,b)
    for c,g in((L,'l'),(R,'r')):
        r=Rot(0,0,ph(c))
        for sg,s in((-1,w1),(1,w2)):
            z=-1.32 if sg<0 else 1.55; q=Pos(*c,z)*r*(Rot(0,180,0) if sg<0 else Rot(0,0,0)); e=lambda x:(0,0,sg*x)
            if sg<0: a.add('sp25',Pos(*c,-.87)*r,s,e(.7),g)
            a.add('tire',q,s,e(1.7),g); a.add('hub',q,s,e(1.7),g); a.add('ad',Pos(*c,z)*r,s,e(2.6),g); a.add('col',Pos(*c,z+(.25 if sg>0 else -.5))*r,s,e(3.2),g)
    a.add('gus',Pos(3.25,.5,F+.032),gus,(0,1.2,.8)); a.screwset('s38',3.0,.75,F+.064,-F,gus)
    # brain bracket sits on the gusset; brain long side runs across the robot
    Y=2.07; X=3.45
    a.add('bmount',Pos(X,Y,-.3),mt,(0,1.4,0))
    for x in(3.0,3.5): a.add('s25',Pos(x,Y-.094,-.25)*Rot(90,0,0),mt,(0,-.5,0)); a.add('nut',Pos(x,Y+.03,-.25)*Rot(-90,0,0),mt,(0,2.0,0))
    B=(X,Y+.72,-.3)
    for p,d in(('brain',(0,0,0)),('btop',(0,.66,0)),('bscr',(0,.64,-.5)),('bbtn',(-.35,.7,1.1)),('bbtn',(.05,.7,1.1)),('bbtn',(-.35,.7,1.5)),('bbtn',(.05,.7,1.5))): a.add(p,Pos(B[0]+d[0],B[1]+d[1],B[2]+d[2]),br,(0,2.2,0))
    for z in(-2,2): a.add('s25',Pos(X-1.53,Y+.45,-.3+z)*Rot(0,-90,0),br,(-1.0,0,0)); a.add('s25',Pos(X+1.53,Y+.45,-.3+z)*Rot(0,90,0),br,(1.0,0,0))
    a.add('batt',Pos(B[0]-.05,B[1]-.42,B[2]+.12),ba,(0,0,3.2))
    pts=[(M[0],1.8,-.6),(M[0],2.5,-.7),(.7,3.0,-1.1),(1.3,3.08,-1.7),(X-1.6,B[1]+.28,-2.0)]
    a.part('cab',cable(pts),'#2B2F36','Smart Cable to Port 1'); a.add('cab',Pos(0,0,0),ca,(0,1.0,0))
def a1_3(): a=Asm('a1-3','res-q-bot'); a.extra['base']=1; bot(a,1,2,3,4,5,6,7,8); a.write(dict(c=[1.0,1.2,0],r=5.4,d=[-10,8,12]),.014)
def a1_4():
    a=Asm('a1-4','bumper-robot'); a.extra.update(base=1,osc=2.6); bot(a,*[1]*8)
    # second gusset turned so its short leg faces the end of the robot
    G=Pos(2.62,-.25,F+.032)*Rot(0,0,-90) # leg A runs along the plate, leg B sticks toward the back
    a.part('gus2',gusset90(2,3,2),'steel','90-degree gusset'); a.add('gus2',G,2,(2.6,0,0)); x=2.62+1.5+.032
    zc=-.45; W=Pos(x,-.25,zc)*Rot(0,90,0)*Rot(0,0,90)
    for p,d,e in(('bb',0,3.6),('br',.2,3.6),('bt',.5,3.6)): a.add(p,W*Pos(0,0,d),2,(e,0,0))
    for z in(-.68,.68): a.add('s1',Pos(x+.2,-.25,zc+z)*Rot(0,90,0),2,(5.2,0,0)); a.add('nut',Pos(x-.07,-.25,zc+z)*Rot(0,-90,0),2,(1.9,0,0))
    a.add('ret',Pos(3.5,-.5,-F)*Rot(0,180,0),3,(0,0,-.9)); a.add('s1',Pos(3.5+.0,-.5,F+.064),3,(0,0,1.6)); a.add('nut',Pos(3.5,-.5,-F-.24),3,(0,0,-1.5))
    a.part('wire',cable([(x+.3,-.25,-1.0),(x+.7,.5,-2.6),(x+.9,1.8,-3.1),(5.35,2.75,-2.6),(5.05,3.07,-2.0)],.05),'redd','Bumper cable to 3-Wire Port A'); a.add('wire',Pos(0,0,0),4,(1.4,0,-1))
    a.write(dict(c=[1.6,1.1,-.3],r=5.8,d=[11,7,-11]),.014)
def a1_7():
    a=Asm('a1-7','double-universal-joint'); H=1.5; d=(3.7,3.0); n=math.hypot(*d); J1=(-.5,-3.0); J2=(-4.2,0); be=math.degrees(math.atan2(d[1],d[0]))
    a.group('i',(0,H,J1[1]),(1,0,0)); a.group('o',(0,H,0),(1,0,0)); a.group('u',(J1[0],H,J1[1]),(d[0]/n,0,-d[1]/n),1,uj=math.cos(math.radians(be)))
    flat=Rot(-90,0,0); a.add('plate25',flat,1,(0,.8,0)); a.add('plate25',Pos(0,-.065,0)*Rot(0,90,0)*flat,1)
    def pair(x,z,y,s,e,al='z'):
        a.add('bear',Pos(x,y,z)*Rot(-90,0,0)*Rot(0,0,90 if al=='z' else 0),s,(0,e,0))
        for q in(-.5,.5): X,Z=(x,z+q) if al=='z' else(x+q,z); a.add('s1',Pos(X,-.1,Z)*Rot(90,0,0),s,(0,-1.2,0)); a.add('nut',Pos(X,y+.19,Z)*Rot(-90,0,0),s,(0,e+.5,0))
    pair(0,0,.035,1,1.6)
    def st(x,z,s,s2,sg): # upright with two bearing flats, bolted to the plate
        a.add('stand',Pos(x,.07,z)*(Rot(0,0,0) if sg>0 else Rot(0,180,0)),s,(0,1.6,0))
        for q,e in((.032,1),(-.222,-1)): a.add('bear',Pos(x+q,1.0,z)*Rot(0,90,0)*Rot(0,0,0)*Rot(0,0,90),s,(e*.7,1.6,0))
        for y in(.5,1.0): a.add('s1',Pos(x+.222,y,z)*Rot(0,90,0),s,(1.6,1.6,0)); a.add('nut',Pos(x-.222,y,z)*Rot(0,-90,0),s,(-1.2,1.6,0))
        pair(x+sg*.55,z,.1,s2,2.4)
    st(0,J1[1],2,2,1); st(-5.5,0,3,3,1)
    def sh(p,x,z,s,e,g,r=Rot(0,0,0)): a.add(p,Pos(x,H,z)*Rot(0,90,0)*r,s,e,g)
    q=Rot(0,-90,0)
    # input shaft and joint half
    sh('sh4',J1[0]+.2+2,J1[1],4,(2.2,0,0),'i'); a.add('yoke',Pos(J1[0],H,J1[1])*Rot(0,-90,0),4,(-1.2,0,0),'i'); a.add('ujc',Pos(J1[0],H,J1[1]),4,(-1.2,0,0),'i')
    ux,uz=-d[0]/n,d[1]/n; mid=((J1[0]+J2[0])/2,(J1[1]+J2[1])/2); al=math.degrees(math.atan2(ux,uz)); UP=(0,1.6,0)
    a.add('sh4',Pos(mid[0],H,mid[1])*Rot(0,al,0),5,UP,'u'); a.add('yoke',Pos(J1[0],H,J1[1])*Rot(0,al+180,0)*Rot(0,0,90),5,(0,1.1,0),'u'); a.add('yoke',Pos(J2[0],H,J2[1])*Rot(0,al,0)*Rot(0,0,90),5,(0,2.1,0),'u')
    a.add('yoke',Pos(J2[0],H,0)*Rot(0,90,0),6,(-.8,0,0),'o'); a.add('ujc',Pos(J2[0],H,0),6,(-.8,0,0),'o'); sh('sh4',J2[0]-.2-2,0,6,(-3.2,0,0),'o'); sh('col',J2[0]-.75,0,6,(0,1.2,0),'o')
    sh('col',-6.2,0,7,(-.6,0,0),'o'); a.add('cam',Pos(-6.45,H,0)*Rot(0,-90,0)*Rot(0,0,-90),7,(-1.6,0,0),'o'); sh('col',-6.9,0,7,(-2.6,0,0),'o')
    sh('col',1.1,J1[1],8,(.7,0,0),'i'); a.add('cr',Pos(1.4,H,J1[1])*Rot(0,90,0)*Rot(0,0,180),8,(1.6,0,0),'i'); sh('col',1.75,J1[1],8,(2.7,0,0),'i')
    a.write(dict(c=[-1.6,.6,0],r=6.6,d=[7,8,11]),.014)
def a1_8():
    a=Asm('a1-8','bevel-gears'); a.group('h',(0,0,0),(1,0,0)); a.group('v',(0,0,0),(0,1,0),2); T=1.65; X=1.31
    a.add('ub',Pos(0,T,0),1); a.add('bear',Pos(0,T+.032,0)*Rot(-90,0,0),1,(0,.9,0)); a.add('bear',Pos(0,T-.032,0)*Rot(90,0,0),1,(0,-.7,0))
    for x in(-.5,.5): a.add('s1',Pos(x,T-.22,0)*Rot(90,0,0),1,(0,-1.5,0)); a.add('nut',Pos(x,T+.222,0)*Rot(-90,0,0),1,(0,1.4,0))
    a.add('bear',Pos(-X+.032,0,0)*Rot(0,90,0),2,(.5,0,0))
    for z in(-.5,.5): a.add('s1',Pos(-X+.222,0,z)*Rot(0,90,0),2,(1.1,0,0)); a.add('nut',Pos(-X-.032,0,z)*Rot(0,-90,0),2,(-1.0,0,0))
    a.add('bear',Pos(X-.032,0,0)*Rot(0,-90,0),2,(-.5,0,0))
    for z in(-.5,.5): a.add('s1',Pos(X+.032,0,z)*Rot(0,90,0),2,(1.3,0,0)); a.add('nut',Pos(X-.222,0,z)*Rot(0,-90,0),2,(-.9,0,0))
    up=lambda y:Pos(0,y,0)*Rot(-90,0,0)
    a.add('sh12',up(.2+6),3,(0,1.6,0),'v'); a.add('col',up(T+.23),3,(0,1.0,0),'v'); a.add('b16',Pos(0,2/3,0)*Rot(90,0,0)*Rot(0,0,180+11.25),3,(0,-.9,0),'v'); a.add('col',up(.2),3,(0,-1.7,0),'v')
    al=lambda x:Pos(x,0,0)*Rot(0,90,0)
    a.add('sh12',al(0),4,(5.0,0,0),'h'); a.add('col',al(.45),4,(0,-.9,0),'h'); a.add('b32',Pos(-1/3,0,0)*Rot(0,90,0)*Rot(0,0,90),4,(0,-1.0,0),'h'); a.add('col',al(-.70),4,(0,-1.4,0),'h'); a.add('col',al(-.98),4,(0,-1.9,0),'h')
    a.add('col',al(-2.9),5,(-.7,0,0),'h'); a.add('cr',Pos(-2.95,0,0)*Rot(0,-90,0)*Rot(0,0,180),5,(-1.6,0,0),'h'); a.add('col',al(-3.55),5,(-3.0,0,0),'h')
    a.write(dict(c=[-.8,1.2,0],r=4.8,d=[-6,3.5,11]))
def a2_3():
    a=Asm('a2-3','cam-and-follower'); a.group('m',(0,0,0),(0,0,1),-1); S0=(0,0)
    a.add('plate15',Pos(0,2.5,0),1); a.add('ub',Pos(0,-1.32,-1.35),1,(0,-.8,0)); a.part('foot',plate(9,9),'steel','Base plate'); a.add('foot',Pos(0,-3.86,-1.0)*Rot(-90,0,0),1,(0,-1.4,0))
    for x in(-1,1): a.screwset('s1',x,-1.0,F,-F,1)
    a.add('bear',Pos(0,-.5,F)*Rot(0,0,90),2,(0,0,.6)); a.add('motor11',Pos(0,0,-F),2,(0,0,-2.2))
    a.add('sh4',Pos(0,0,.35),3,(0,0,3.6),'m'); a.add('sp',Pos(0,0,F+.19),3,(0,0,.6),'m'); a.add('camr',Pos(0,0,.52),3,(0,0,1.4),'m'); a.add('col',Pos(0,0,.68),3,(0,0,2.2),'m')
    # follower height for each cam angle: a small wheel resting on the cam's edge, turning clockwise
    N=180; rr=.2; tab=[]
    for k in range(N):
        t=k*360/N; best=0
        for j in range(720):
            w=j*.5; r=camr(w+t); x=r*math.cos(math.radians(w)); y=r*math.sin(math.radians(w))
            if abs(x)<rr and y>0: best=max(best,y+math.sqrt(rr*rr-x*x))
        tab.append(round(best,3))
    a.groups['f']=dict(o=[0,0,0],a=[0,1,0],r=0,lift=[round(v-tab[0],3) for v in tab])
    y0=tab[0]
    a.add('fbr',Pos(0,4.4,.24),4,(0,0,1.4))
    for x in(-.75,.75):
        for y in(3.9,4.9): a.add('s1',Pos(x,y,.30),4,(0,0,2.6)); a.add('nut',Pos(x,y,-F-.12),4,(0,0,-.8))
    a.add('fol',Pos(0,y0,.52),5,(0,1.4,0),'f'); a.add('rol',Pos(0,y0,.52),5,(0,1.4,0),'f'); a.add('star',Pos(0,y0+5.6,.68),6,(0,.5,1.2),'f')
    print('follower moves',round(max(tab)-min(tab),2),'in'); a.write(dict(c=[0,2.3,0],r=7.6,d=[7,3,13]))
def a2_4():
    a=Asm('a2-4','chain-drive'); n=64; T=18; k=1/(2*math.sin(math.pi/T)); p=9/(n/2-math.pi*k); r=k*p; X=4.5; Z=.75
    a.group('s',(-X,0,0),(0,0,1),-1); a.group('t',(X,0,0),(0,0,1),-1); a.add('plate25',Pos(0,0,0),1)
    for x in(-4.5,4.5): a.add('ub',Pos(x,-1.3,-1.36),1,(0,-1.0,0)); a.screwset('s1',x-1,-1.0,F,-F,1); a.screwset('s1',x+1,-1.0,F,-F,1)
    a.part('spr',sprocket(T,p),'black','Sprocket, 18 teeth'); a.part('lnk',link(p),'gray','Chain link')
    for x,g in((-X,'s'),(X,'t')):
        for z,f in((F,0),(-F,180)): a.add('bear',Pos(x,0,z)*Rot(0,f,0),2,(0,0,.6 if not f else -.6))
        for d in(-.5,.5): a.screwset('s1',x+d,0,F+.19,-F-.19,2)
        a.add('sh4',Pos(x,0,.9),2,(0,0,3.0),g); a.add('col',Pos(x,0,-.55),2,(0,0,-1.6),g); a.add('spr',Pos(x,0,Z)*Rot(0,0,90 if 0 else 90-180/T*0),2,(0,0,1.6),g); a.add('col',Pos(x,0,Z+.26),2,(0,0,2.4),g)
    P_=2*X; A=math.pi*r; Lc=2*P_+2*A
    def at(s):
        s%=Lc
        if s<P_: return(-X+s,r,0)
        s-=P_
        if s<A: t=math.pi/2-s/r; return(X+r*math.cos(t),r*math.sin(t),t-math.pi/2)
        s-=A
        if s<P_: return(X-s,-r,-math.pi)
        s-=P_; t=-math.pi/2-s/r; return(-X+r*math.cos(t),r*math.sin(t),t-math.pi/2)
    a.extra['path']=dict(x=X,r=round(r,5),z=0)
    for j in range(n): s=(j+.5)*Lc/n; x,y,t=at(s); a.add('lnk',Pos(x,y,Z)*Rot(0,0,math.degrees(t)),3,(0,0,2.2),None,q=round(s,4))
    a.add('col',Pos(-X,0,1.5),4,(0,0,.8),'s'); a.add('cr',Pos(-X,0,1.8),4,(0,0,1.6),'s'); a.add('col',Pos(-X,0,2.1),4,(0,0,2.8),'s')
    a.part('push',Box(.12,.75,.4),'red','Pusher'); s=.8; a.add('push',Pos(-X+s,r+.45,Z),5,(0,1.2,0),None,q=s,top=.45); a.add('cube',Pos(-X+s+.65,r+.68,Z),5,(0,2.0,0),None,q=s+.65,top=.68)
    print('chain pitch',round(p,3),'sprocket radius',round(r,3)); a.write(dict(c=[0,-.4,.3],r=6.4,d=[-5,5,14]))
if __name__=='__main__':
    for k in sys.argv[1:] or ['a1_1','a1_2','a1_3','a1_4','a1_7','a1_8','a2_3','a2_4']: globals()[k]()
