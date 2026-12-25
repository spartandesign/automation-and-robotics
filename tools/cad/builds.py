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
    if back: a.add('ret',Pos(*M,-F)*Rot(0,180,0),st[1],(0,0,-.55)); a.add('s38',Pos(M[0]-.5,M[1],F),st[1],(0,0,.7)); a.add('nut',Pos(M[0]-.5,M[1],-F-.24),st[1],(0,0,-1.05))
    axle(a,M,'sh3',-1.2,3,'g60',st[2],'m')
    if crank:
        for p,z,e in(('cr',1.14,.8),('col',1.43,2.0)):
            i=a.add(p,Pos(*M,z),st[3],(0,0,e),'m'); T=(Pos(*R,z)*Rot(0,0,ph(R)-90)).wrapped.Transformation(); i['mv']=1; i['t2']=[round(T.Value(r,c),5) for r in(1,2,3) for c in(1,2,3,4)]
        a.extra['alt']=dict(g='r',k=-.8)
    for c in(L,R):
        a.add('bear',Pos(*c,F),st[4],(0,0,.55))
        s=1 if c is L else -1 # the retainer points toward the big gear
        a.add('ret',Pos(*c,-F)*(Rot(180,0,0) if s>0 else Rot(0,180,0)),st[4],(0,0,-.55))
        for d in(-.5,.5): a.screwset('s1',c[0]+d,c[1],F+.19,-F-(.12 if d==.5*s else 0),st[4])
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
    a.add('ret4',Pos(3.5,-.5,-F)*Rot(0,180,0),3,(0,0,-.9)); a.add('s1',Pos(3.5+.0,-.5,F+.064),3,(0,0,1.6)); a.add('nut',Pos(3.5,-.5,-F-.24),3,(0,0,-1.5))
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
FL='steel'
def bolt(a,kind,at,out,t,step,e1=.9,e2=.6): # screw with its head at `at`, facing `out`; the nut goes on after `t` inches of parts
    o=Vector(*out); q=Vector(*at); a.add(kind,Plane(q,z_dir=o).location,step,tuple(o*e1)); n=q-o*t; a.add('nut',Plane(n,z_dir=o*-1).location,step,tuple(o*-e2))
def cardstock(a):
    pet=Sketch()
    for k in range(12): pet+=Rot(0,0,30*k)*Pos(1.12,0)*Ellipse(.62,.27)
    a.part('petal',extrude(pet+Circle(.9),.05),'#F4B81C','Cardstock petals'); a.part('disc',extrude(Circle(.82),.05),'#7A4A21','Cardstock face')
    a.part('eyew',extrude(Pos(-.28,.18)*Circle(.17)+Pos(.28,.18)*Circle(.17),.03),'#FFFFFF','Eyes'); a.part('eyeb',extrude(Pos(-.25,.17)*Circle(.085)+Pos(.31,.17)*Circle(.085),.03),'#14181F','Eyes')
    a.part('smile',extrude((Circle(.46)-Circle(.38))&Pos(0,-.45)*Rectangle(1,.62),.03),'#FFFFFF','Smile')
    lf=Sketch()
    for m in(-1,1): lf+=Pos(m*.78,.16)*Rot(0,0,m*24)*Ellipse(.62,.24)
    a.part('leaf',extrude(lf+Rectangle(.4,.3),.05),'#4E9A3B','Cardstock leaves')
    g=[(-3.2,0)]
    for k in range(17): x=-3.2+k*.4; g+=[(x+.03,.35),(x+.2,.95+.22*((k*7)%4)/3),(x+.37,.35)] if k<16 else []
    a.part('grass',extrude(make_face(Polyline(*g,(3.2,0),close=True)),.05),'#4E9A3B','Cardstock grass')
def a2_3():
    a=Asm('a2-3','cam-and-follower'); a.group('m',(0,0,0),(0,0,1),-1); a.extra['near']=1; cardstock(a); F1=-3.78; Zg=.3125
    a.part('s5',screw(.5),'zinc','Screw, 1/2 inch'); a.part('gus5',gusset90(2,3,3),'steel','90-degree gusset')
    # 1 base: two long plates crossed (12.5 in each way)
    a.add('plate25',Pos(0,F1-.031,Zg-1)*Rot(90,0,0),1,(0,.8,0)); a.add('plate25',Pos(0,F1-.094,Zg-2.5)*Rot(0,90,0)*Rot(90,0,0),1,(0,-.4,0))
    for x in(-1,1):
        for z in(Zg-.5,Zg-1.5): bolt(a,'s38',(x,F1-.125,z),(0,-1,0),.125,1,.9,1.5)
    # 2 tower: tall plate, U-shaped bracket behind it, gusset in front
    a.add('plate15',Pos(0,0,0),2,(0,.9,0)); a.add('ub',Pos(0,-2.5,-F-.031)*Rot(90,0,0),2,(0,0,-1.5)); a.add('gus5',Pos(0,-2.25,F+.031)*Rot(180,0,0),2,(0,0,1.3))
    for x in(-.25,.25): bolt(a,'s38',(x,-3.75+.03,Zg),(0,1,0),.19,2,1.1,.5)
    for x,y in((-.25,-2.75),(.25,-2.75)): bolt(a,'s5',(x,y,F+.0625),(0,0,1),.19,2,2.0,2.3)
    for x in(-1,1): bolt(a,'s5',(x,-1.5,F),(0,0,1),.125,2,1.4,2.3)
    # 3 side supports
    for m in(-1,1):
        zz=Zg-1.69; a.add('stand',Pos(m*1.345,F1+.031,zz)*Rot(0,0 if m>0 else 180,0),3,(m*1.3,0,0))
        bolt(a,'s38',(m*1.75,F1+.0625,zz),(0,1,0),.19,3,1.0,.5); bolt(a,'s38',(m*1.376,-2.6,zz),(m,0,0),.1,3,2.4,.6)
    # 4 motor
    a.add('bear',Pos(0,-.5,F)*Rot(0,0,90),4,(0,0,.7)); a.add('motor11',Pos(0,0,-F),4,(0,0,-1.9))
    for y in(-.5,-1.0): a.add('s5',Pos(0,y,F+.19),4,(0,0,1.4))
    # 5 cam
    a.add('sh3',Pos(0,0,-.1),5,(0,0,3.2),'m'); a.add('sp',Pos(0,0,F+.2),5,(0,0,.5),'m'); a.add('cam',Pos(0,0,.52),5,(0,0,1.2),'m'); a.add('col',Pos(0,0,.68),5,(0,0,2.0),'m')
    N=180; rr=.2; tab=[]
    for k in range(N):
        t=k*360/N; best=0
        for j in range(720):
            w=j*.5; r=camr(w+t); x=r*math.cos(math.radians(w)); y=r*math.sin(math.radians(w))
            if abs(x)<rr and y>0: best=max(best,y+math.sqrt(rr*rr-x*x))
        tab.append(round(best,3))
    a.groups['f']=dict(o=[0,0,0],a=[0,1,0],r=0,lift=[round(v-tab[0],3) for v in tab]); y0=tab[0]
    # 6 guide, 7 follower
    a.add('fbr',Pos(0,3.0,.22),6,(0,0,1.4))
    for x in(-.75,.75):
        for y in(2.5,3.5): bolt(a,'s1',(x,y,.28),(0,0,1),.315,6,2.4,.7); a.add('sp',Pos(x,y,F),6,(0,0,.6))
    a.part('folg',follower(),'green','Cam follower'); a.add('folg',Pos(0,y0,.47),7,(0,2.0,0),'f'); a.add('rol',Pos(0,y0,.47),7,(0,2.0,0),'f')
    # 8 Brain and battery, down low on the back
    B=(0,F1+.77,-5.45); R=Rot(0,180,0); L=lambda x,y,z:Pos(*B)*R*Pos(x,y,z)
    a.add('bmount',Pos(0,F1+.031,B[2]),8,(0,.7,0)); a.add('brain',L(0,0,0),8,(0,2.2,0)); a.add('btop',L(0,.66,0),8,(0,2.2,0)); a.add('bscr',L(0,.64,-.5),8,(0,2.2,0))
    for u,v in((-.35,1.1),(.05,1.1),(-.35,1.5),(.05,1.5)): a.add('bbtn',L(u,.7,v),8,(0,2.2,0))
    for m in(-1,1):
        for v in(-2,2): a.add('s25',Pos(m*1.53,F1+.5,B[2]+v)*Rot(0,90*m,0),8,(m*1.0,0,0))
    a.add('batt',L(-.05,-.42,.12),8,(0,0,-3.4))
    for z in(-1.0,1.0): bolt(a,'s38',(0,F1-.156,Zg-6+z),(0,-1,0),.22,8,.6,.9)
    # 9 sensor and cables
    zs=Zg+3.0; a.add('gus5',Pos(0,F1+.031+1.5,zs)*Rot(180,0,0)*Rot(0,180,0),9,(0,1.0,0))
    for x in(-.25,.25): bolt(a,'s38',(x,F1+.0625,zs-.75),(0,1,0),.13,9,1.6,.5)
    sb=fillet(Box(1.7,.95,.5).edges(),.1)-Pos(0,0,.25)*extrude(Circle(.3),.1,both=True)-Pos(-.62,0,.25)*extrude(Circle(.13),.12,both=True)-Pos(.62,0,.25)*extrude(Circle(.13),.12,both=True)
    yS=F1+1.2; a.part('opt',sb,'black','Optical sensor'); a.part('lens',extrude(Circle(.27),.06),'#6C7A8F','Optical sensor window'); a.add('opt',Pos(0,yS,zs+.29),9,(0,1.0,1.3)); a.add('lens',Pos(0,yS,zs+.46),9,(0,1.0,1.3),None,lit=1)
    a.part('cm',cable([(0,1.45,-.93),(.1,2.1,-1.1),(.9,1.9,-2.2),(1.75,.2,-3.3),(2.0,-1.6,-3.7),(1.62,F1+1.05,-3.75)]),'black','Smart Cable to Port 1'); a.add('cm',Pos(0,0,0),9,(1.6,.6,0))
    a.part('cs',cable([(.3,yS,zs+.05),(.9,yS-.2,zs-.5),(2.1,F1+.2,zs-1.6),(2.75,F1+.12,-.6),(2.7,F1+.14,-2.6),(2.2,F1+.7,-4.0),(1.62,F1+1.05,-4.17)]),'black','Smart Cable to Port 2'); a.add('cs',Pos(0,0,0),9,(1.6,.2,0))
    # 10 decoration
    hy=y0+6.0
    for k,z in(('petal',.63),('disc',.685),('eyew',.74),('eyeb',.775),('smile',.74)): a.add(k,Pos(0,hy,z),10,(0,.4,1.6+z),'f')
    a.add('leaf',Pos(0,y0+3.95,.625),10,(0,0,1.2),'f'); a.add('grass',Pos(0,F1+.03,zs-.12),10,(0,0,2.6))
    # your hand (only in the viewer): slides up to the sensor
    hd=extrude(RectangleRounded(1.7,1.8,.4),.45)
    for k,(x,l) in enumerate(((-.63,1.25),(-.21,1.5),(.21,1.42),(.63,1.1))): hd+=Pos(x,.8+l/2)*extrude(RectangleRounded(.37,l+.3,.18),.38)
    hd+=Pos(1.05,.1)*Rot(0,0,-38)*extrude(RectangleRounded(.4,1.4,.19),.38)+Pos(0,-1.2)*extrude(RectangleRounded(1.2,1.2,.2),.42)
    a.part('hand',hd,'#C98B62','Your hand'); a.add('hand',Pos(0,yS-.1,zs+2.6),1,(0,0,0),None,act=[0,0,6.5])
    print('follower moves',round(max(tab)-min(tab),2),'in'); a.write(dict(c=[.4,2.2,-1.0],r=9.1,w=7.4,d=[7.5,3.2,12]))
CG=dict(s0=.62,th=1.0,fall=.8)
def cargo(D,u): # where a cube is after the chain has moved u inches: x, y, turn, size. The viewer has the same steps.
    X,r,h=D['X'],D['r'],D['h']; A=2*X-CG['s0']
    if u<A: return(-X+CG['s0']+u,r+h,0,min(1,u/.5))
    w=u-A; t=w/r
    if t<CG['th']: return(X+(r+h)*math.sin(t),(r+h)*math.cos(t),-t,1)
    q=(w-CG['th']*r)/CG['fall']; a=CG['th']; x,y=X+(r+h)*math.sin(a),(r+h)*math.cos(a)
    if q<1: return(x+(D['x2']-x)*q,y+(D['y2']-y)*(.45*q+.55*q*q),-a+(a-math.pi/2)*min(1,q*1.15)*1,1)
    v=D['cyc']-D['gone']; return(D['x2'],D['y2'],-math.pi/2,max(0,min(1,(v-u)/.5)))
def a2_4():
    a=Asm('a2-4','assembly-line'); n=64; T=18; k=1/(2*math.sin(math.pi/T)); p=9/(n/2-math.pi*k); r=k*p; X=4.5; Z=.7; FY=-2.78; ZF=1.40; IN=ZF-F
    a.group('s',(-X,0,0),(0,0,1),-1); a.group('t',(X,0,0),(0,0,1),-1)
    a.part('post',Rot(0,0,90)*plate(9,1),'steel','Steel bar, 1 × 9'); a.part('bar25',plate(25,1),'steel','Steel bar, 1 × 25'); a.part('gus5',gusset90(2,3,3),'steel','90-degree gusset')
    a.part('spr',sprocket(T,p),'green','Sprocket'); L=link(p); a.part('lnk',L,'gray','Chain link'); a.part('flap',L+Pos(0,.45,0)*fillet(Box(.16,.8,.86).edges(),.05)+Pos(0,.1,0)*Box(.3,.12,.86),'#3E8E5A','Tank tread link')
    CB='#C79A63'
    # 1 back of the frame
    for m in(-1,1):
        x=3*m; xg=x+.25*m; a.add('plate15',Pos(xg,FY-.031,.6875)*Rot(90,0,0),1,(0,-.6,0)); a.add('post',Pos(x,-.5,-.0625),1,(0,0,-.5))
        a.add('gus5',Pos(xg,-1.25,-.125)*Rot(180,0,0)*Rot(0,180,0),1,(0,0,-1.4))
        for y in(-2.5,-1.5): bolt(a,'s38',(x,y,-.031),(0,0,1),.13,1,1.0,2.2)
        for d in(-.25,.25): bolt(a,'s38',(xg+d,FY+.0625,-.875),(0,1,0),.13,1,1.4,.9)
        for y in(1.5,.5): bolt(a,'s38',(x,y,F),(0,0,1),.125,1,1.0,1.2)
    a.add('plate25',Pos(0,.5,0),1,(0,.5,.5))
    # 2 shafts and sprockets
    for m,g in((-1,'s'),(1,'t')):
        x=m*X; a.add('bear',Pos(x,0,-F)*Rot(0,180,0),2,(0,0,-.7))
        for d in(-.5,.5): bolt(a,'s38',(x+d,0,F),(0,0,1),.25,2,.9,1.3)
        a.add('sh3',Pos(x,0,.85 if m<0 else .7),2,(0,0,3.6),g); a.add('col',Pos(x,0,-.5),2,(0,0,-1.6),g); a.add('col',Pos(x,0,.17),2,(0,0,1.2),g); a.add('spr',Pos(x,0,Z)*Rot(0,0,90),2,(0,0,2.0),g)
    # 3 chain; a tank tread link after every 15 chain links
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
    for j in range(n): s=(j+.5)*Lc/n; x,y,t=at(s); a.add('flap' if j%16==0 else 'lnk',Pos(x,y,Z)*Rot(0,0,math.degrees(t)),3,(0,0,1.9),None,q=round(s,4))
    # 4 front of the frame
    a.add('bar25',Pos(0,0,ZF),4,(0,0,1.0)); a.add('bar25',Pos(0,1.5,ZF),4,(0,0,1.0))
    for m in(-1,1):
        x=3*m; xg=x+.25*m; a.add('post',Pos(x,-.5,ZF+.0625),4,(0,0,1.7)); a.add('gus5',Pos(xg,-1.25,ZF+.125)*Rot(180,0,0),4,(0,0,2.6))
        for y in(1.5,0): bolt(a,'s38',(x,y,IN),(0,0,-1),.125,4,.0,2.3)
        for y in(-2.5,-1.5): bolt(a,'s38',(x,y,ZF+.031),(0,0,-1),.13,4,-.7,3.2)
        for d in(-.25,.25): bolt(a,'s38',(xg+d,FY+.0625,ZF+.875),(0,1,0),.13,4,1.8,.6)
        a.add('bear',Pos(m*X,0,ZF+F),4,(0,0,1.8))
        for d in(-.5,.5): bolt(a,'s38',(m*X+d,0,IN),(0,0,-1),.25,4,.0,2.4)
    a.add('col',Pos(X,0,ZF+.24),4,(0,0,2.8),'t')
    # 5 crank
    a.add('cr',Pos(-X,0,1.68),5,(0,0,1.0),'s'); a.add('col',Pos(-X,0,1.98),5,(0,0,2.2),'s')
    # 6 cardboard ramp and signs
    x0,y0,x1,y1,xe=6.62,.15,8.75,-2.1,10.35; t=.07; W=1.5; prof=[(x0,FY),(x0,y0),(x1,y1),(xe,y1),(xe,FY)]; rail=[(x0,FY),(x0,y0+.45),(x1+.1,y1+.55),(xe,y1+.55),(xe,FY)]
    top=[(x0,y0),(x1,y1),(xe,y1),(xe,y1-t),(x1-.03,y1-t),(x0,y0-t*1.5)]
    f=lambda q,w:extrude(make_face(Polyline(*q,close=True)),w); a.part('ramp',Pos(0,0,Z-W/2)*f(top,W)+Pos(0,0,Z-W/2-t)*f(rail,t)+Pos(0,0,Z+W/2)*f(rail,t)+Pos(xe+t/2,(FY+y1+.75)/2,Z)*Box(t,y1+.75-FY,W+2*t),CB,'Cardboard ramp'); a.add('ramp',Pos(0,0,0),6,(1.8,0,0))
    for nm,x,col in(('START',-X,'#2E7D46'),('FINISH',X,'#C55A11')):
        a.part('sg'+nm,extrude(RectangleRounded(2.2,.75,.1),.05)+Pos(-.6,-.55)*extrude(Rectangle(.3,.6),.05)+Pos(.6,-.55)*extrude(Rectangle(.3,.6),.05),col,nm.title()+' sign'); a.part('tx'+nm,extrude(Text(nm,.44,font_style=FontStyle.BOLD),.03),'#FFFFFF',nm.title()+' sign')
        a.add('sg'+nm,Pos(x,2.95-.4,-.09),6,(0,1.0,0)); a.add('tx'+nm,Pos(x,2.95-.4,-.04),6,(0,1.0,0))
    # 7 cubes
    D=dict(X=X,r=round(r,5),h=.6,cyc=round(3*Lc/4,4),gone=3.6,x2=9.55,y2=y1+.5,**CG); a.extra['cargo']=D
    for j,col in enumerate(('#2E75B6','#D3202E','#F2C230')):
        ph=round(.5*Lc/n*0+.35+j*Lc/4,4); x,y,t,_=cargo(D,ph); a.part(f'cube{j}',chamfer(Box(1,1,1).edges(),.05),col,'Cube'); a.add(f'cube{j}',Pos(x,y,Z)*Rot(0,0,math.degrees(t)),7,(0,1.4,0),None,cg=ph)
    a.write(dict(c=[1.7,-.3,.6],r=6.4,w=10.2,d=[-2.6,5.0,13]))
if __name__=='__main__':
    for k in sys.argv[1:] or ['a1_1','a1_2','a1_3','a1_4','a1_7','a1_8','a2_3','a2_4']: globals()[k]()
