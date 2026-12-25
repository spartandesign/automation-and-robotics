"""Simplified VEX-size parts (inches). Our own models for teaching, not VEX CAD files."""
from build123d import *
import math
P=.5; C=dict(steel='#AEB6C0',red='#D3202E',black='#23262B',green='#1F6B4A',zinc='#D5DAE0')
def plate(nx,ny):
    b=Box(nx*P,ny*P,.0625); pts=[((i-(nx-1)/2)*P,(j-(ny-1)/2)*P) for i in range(nx) for j in range(ny)]+[((i-(nx-2)/2)*P,(j-(ny-2)/2)*P) for i in range(nx-1) for j in range(ny-1)]
    return b-extrude(Sketch()+[Pos(x,y)*Rectangle(.182,.182) for x,y in pts],.1,both=True)
def gear(T,w=.5,bore=.25):
    r=T/48; ro=(T+2)/48; ri=(T-2.5)/48; p=2*math.pi/T; pts=[]
    for k in range(T):
        for da,rr in((-.30,ri),(-.25,r-.01),(-.11,ro),(.11,ro),(.25,r-.01),(.30,ri)): a=(k+da)*p; pts.append((rr*math.cos(a),rr*math.sin(a)))
    g=extrude(make_face(Polyline(*pts,close=True)),w/2,both=True); rim=ri-.14; hub=.36
    ring=extrude(Circle(rim)-Circle(hub),.15)
    g-=Pos(0,0,w/2-.15)*ring; g-=Pos(0,0,-w/2)*ring; n=6; m=(rim+hub)/2; hr=min(.17,(rim-hub)/2-.05)
    g-=extrude(Sketch()+[Pos(m*math.cos(a),m*math.sin(a))*Circle(hr) for a in [2*math.pi*i/n+.5 for i in range(n)]],w,both=True)
    return g-Box(bore,bore,2*w)
def bearing(): # three holes, 0.5 in apart
    return extrude(SlotOverall(1.42,.44),.19)-extrude(Sketch()+[Pos(x,0)*Circle(.085) for x in(-P,0,P)],.4,both=True)
def retainer(): # shaft hole at 0, nut pocket at P, square peg at 2P (the peg points to -z, into the plate)
    b=extrude(Circle(.2),.19)+extrude(Pos(P/2,0)*Rectangle(P,.3),.12)+extrude(Pos(1.5*P,0)*Rectangle(P,.24),.12)+Pos(P,0)*extrude(Circle(.255),.27)+Pos(2*P,0)*extrude(Circle(.15),.14)+Pos(2*P,0,-.09)*Box(.17,.17,.2)
    return b-extrude(Sketch()+[Pos(x,0)*Circle(.085) for x in(0,P)],.6,both=True)-Pos(P,0,.12)*extrude(RegularPolygon(.195,6),.3)
def retainer4():
    b=extrude(SlotOverall(1.36,.40),.12)+extrude(Circle(.24),.19)+Pos(P,0)*extrude(Circle(.19),.30)
    return b-extrude(Sketch()+[Pos(x,0)*Circle(.085) for x in(-P,0)],.6,both=True)-Pos(P,0,.12)*extrude(RegularPolygon(.12,6),.3)
def screw(L): # head sits at z>0, threads go to -z
    h=extrude(Circle(.155),.095); h=fillet(h.edges().filter_by(GeomType.CIRCLE).sort_by(Axis.Z)[-1],.06); return h+Pos(0,0,-L)*extrude(Circle(.08),L)-Pos(0,0,.045)*extrude(RegularPolygon(.055,6),.1)
def nut(): return extrude(RegularPolygon(.19,6)-Circle(.08),.12)
def shaft(L): return Box(.125,.125,L)
def collar(): return chamfer(extrude(Circle(.22),.25).edges(),.03)-Box(.13,.13,1)
def spacer(): return extrude(Circle(.19)-Circle(.095),.125)
def adapter(): return Box(.246,.246,.5)-Box(.128,.128,1)
def crank(): # hub at 0,0; handle one inch away
    a=extrude(make_hull((Circle(.25)+Pos(0,1.0)*Circle(.19)).edges()),.28)+Pos(0,1.0,.28)*extrude(Circle(.17),1.0); return a-Box(.13,.13,2)
C.update(tire='#4A4F57',gray='#6B717B',screen='#101826',green2='#1F6B4A',blue='#2E75B6',yellow='#F2C230',redd='#B3202A')
def motor(w=1.3,h=2.6,d=1.1,up=.25,g=.3): # posts touch z=0, body sits g behind it; shaft hole at 0,0
    b=fillet(Box(w,h,d).edges(),.09); b=Pos(0,up,-d/2)*b; b-=Pos(0,up+h/2,-d/2)*Box(.34,.2,.22); b-=Pos(0,0,0)*Box(.14,.14,.7)
    b=Pos(0,0,-g)*b
    for y in(-.5,-1.0): b+=Pos(0,y,-g-.05)*extrude(Circle(.2),g+.05)-Pos(0,y,-g)*extrude(Circle(.085),1)
    for k in range(5): b-=Pos(w/2,up-.35+k*.17,-d/2)*Box(.05,.07,.6)
    return b
def tire(r=1.375,w=.9): return fillet((extrude(Circle(r)-Circle(.97),w/2,both=True)).edges().group_by(SortBy.LENGTH)[-1],.16) if 0 else chamfer(extrude(Circle(r),w/2,both=True).edges(),.14)-extrude(Circle(.97),w,both=True)
def hub(w=.8): # outer face at +z is open, so a collar fits inside
    b=extrude(Circle(.975)-Circle(.86),w/2,both=True)+extrude(Circle(.3),.25,both=True); s=Sketch()
    for i in range(10): s+=Rot(0,0,36*i)*Pos(.57,0)*Rectangle(.62,.075)
    return b+Pos(0,0,-.05)*extrude(s,.1,both=True)-Box(.25,.25,2)
def spacer25(): return extrude(RegularPolygon(.2,6)-Circle(.095),.25)
def holes(nx,ny,both=True):
    p=[((i-(nx-1)/2)*P,(j-(ny-1)/2)*P) for i in range(nx) for j in range(ny)]
    if both: p+=[((i-(nx-2)/2)*P,(j-(ny-2)/2)*P) for i in range(nx-1) for j in range(ny-1)]
    return extrude(Sketch()+[Pos(*q)*Rectangle(.182,.182) for q in p],.1,both=True)
T0=.0625
def gusset90(w=2,a=3,b=3): # leg A in the XY plane (up from y=0), leg B back along -z at the top
    A=Pos(0,a*P/2,0)*(Box(w*P,a*P,T0)-holes(w,a)); B=Pos(0,a*P,-b*P/2)*Rot(90,0,0)*(Box(w*P,b*P,T0)-holes(w,b)); return A+B
def brainmount(): # floor in XZ, flanges up; 5 in long along z
    f=Rot(90,0,0)*(Box(3.0,5,T0)-holes(6,10)); s=Rot(0,90,0)*(Box(5,.8,T0)-extrude(Sketch()+[Pos((i-4)*.5,(i%2)*.3-.1)*Rectangle(.182,.182) for i in range(9)],.1,both=True))
    return f+Pos(-1.5,.4,0)*s+Pos(1.5,.4,0)*s
def brain(): # long side along z, screen up
    b=chamfer(Box(3.3,1.3,5.3).edges(),.16); b-=Pos(-.05,-.42,.4)*Box(2.3,.62,5.4)
    for k in range(5): b-=Pos(-1.62,.28,-1.7+k*.42)*Box(.12,.26,.26); b-=Pos(1.62,.28,-1.7+k*.42)*Box(.12,.26,.26)
    return b
def braintop(): return chamfer(Box(2.7,.05,4.7).edges().sort_by(Axis.Y)[-4:],.01) if 0 else Box(2.7,.06,4.7)-Pos(-.0,0,-.5)*Box(1.5,1,2.0)
def screen(): return Box(1.48,.05,1.98)
def button(): return Box(.3,.08,.3)
def battery(): return chamfer(Box(2.2,.56,5.1).edges(),.05)
def cable(pts,r=.075): 
    l=Spline(*pts); return sweep(Plane(l@0,z_dir=l%0)*Circle(r),path=l)
def bumperbase(): return extrude(RectangleRounded(1.0,1.7,.2),.2)-extrude(Sketch()+[Pos(0,y)*Circle(.085) for y in(-.68,.68)],.5)
def bumperring(): return extrude(RectangleRounded(.86,.86,.25),.32)
def bumperbtn(): return fillet(extrude(RectangleRounded(1.0,1.0,.28),.28).edges().sort_by(Axis.Z)[-8:],.08)
def ubracket(nx=5,nz=5,leg=5): # top at y=0, legs go down
    t=Rot(90,0,0)*(Box(nx*P+.12,nz*P,T0)-holes(nx,nz)); s=Rot(0,90,0)*(Box(nz*P,leg*P,T0)-holes(nz,leg)); x=nx*P/2+.06
    return t+Pos(-x,-leg*P/2,0)*s+Pos(x,-leg*P/2,0)*s
def bevel(T,dist,hubl,face=.32): # outer pitch circle at z=0, narrows toward the apex at z=+dist
    r=T/48; k=face; pts=lambda s:[(s*rr*math.cos((n+d)*2*math.pi/T),s*rr*math.sin((n+d)*2*math.pi/T)) for n in range(T) for d,rr in((-.27,r-.045),(-.12,r+.04),(.12,r+.04),(.27,r-.045))]
    a=Plane.XY*make_face(Polyline(*pts(1),close=True)); b=Plane.XY.offset(dist*k)*make_face(Polyline(*pts(1-k),close=True))
    g=loft([a,b],ruled=True)+Pos(0,0,-hubl)*extrude(Circle(min(.24,r*.75)),hubl); return g-Box(.13,.13,4)
def yoke(): # half of a universal joint: shaft side at -z, pivot at z=0
    b=Pos(0,0,-.42)*extrude(Circle(.16),.26)+Pos(.115,0,-.16)*extrude(Rectangle(.09,.2),.25)+Pos(-.115,0,-.16)*extrude(Rectangle(.09,.2),.25); return b-Pos(0,0,-.4)*Box(.13,.13,.3)
def camr(a): # radius of the drop-off cam at angle a (degrees), read off the parts list drawing
    a=((a+180)%360); return .36+a/360*1.88
def dropcam(w=.28):
    p=[(camr(a-180)*math.cos(math.radians(a-180)),camr(a-180)*math.sin(math.radians(a-180))) for a in [x*359.5/90 for x in range(91)]]
    b=extrude(make_face(Polyline(*p,close=True)),w/2,both=True)+extrude(Circle(.34),w/2,both=True)
    h=[(i*.5,j*.5) for i in range(-4,4) for j in range(-3,4) if (i or j) and math.hypot(i*.5,j*.5)+.2<camr(math.degrees(math.atan2(j,i))) and math.hypot(i,j)>1.1]
    h=[q for q in h if not(q[0]<0 and -.2<q[1]<.2)]
    return b-extrude(Sketch()+[Pos(*q)*Circle(.085) for q in h],1,both=True)-Box(.13,.13,2)
def stand(): # angle gusset: base on y=0, upright in the YZ plane at x=0
    u=Rot(0,90,0)*(Pos(0,1,0)*Box(.6,2,T0)-Pos(0,1.05,0)*Box(.19,1.5,1)); b=Pos(.4,0,0)*Rot(90,0,0)*(Box(.86,1.0,T0)-Box(.5,.19,1)); w=Pos(.03,.0,.27)*extrude(make_face(Polyline((0,0),(.6,0),(0,.8),close=True)),.05); return u+b+w
def sprocket(T,p,w=.2):
    r=p/2/math.sin(math.pi/T); s=Circle(r+.09); 
    g=extrude(s,w/2,both=True)-extrude(Sketch()+[Pos(r*math.cos((k+.5)*2*math.pi/T),r*math.sin((k+.5)*2*math.pi/T))*Circle(.125) for k in range(T)],1,both=True)
    g-=extrude(Sketch()+[Pos(.62*math.cos(a),.62*math.sin(a))*Circle(.17) for a in [i*math.pi/3 for i in range(6)]],1,both=True)
    return g+extrude(Circle(.34),.25,both=True)-Box(.13,.13,2)
def link(p,w=.44): # rolls along x, centered
    a=extrude(SlotOverall(p+.2,.2),.07); return Pos(0,0,w/2-.07)*a+Pos(0,0,-w/2)*a+Pos(-p/2,0,-w/2)*extrude(Circle(.095),w)
def follower(L=5.0): return Pos(0,L/2+.1,0)*(Box(.44,L,.3)-extrude(Sketch()+[Pos(0,(i-4.5)*.5)*Circle(.085) for i in range(10)],1,both=True))+Pos(0,0,.11)*extrude(SlotOverall(.7,.3,),.04) if 0 else Pos(0,L/2+.12,0)*(Box(.44,L,.3)-extrude(Sketch()+[Pos(0,(i-4.5)*.5)*Circle(.085) for i in range(10)],1,both=True))+Pos(0,.05,.13)*Box(.2,.4,.05)+Pos(0,.05,-.13)*Box(.2,.4,.05)
def roller(): return extrude(Circle(.2),.1,both=True)
def fbracket(): # holds the follower against a plate behind it
    return Box(1.9,1.4,.12)+Pos(-.36,0,.2)*Box(.2,1.4,.4)+Pos(.36,0,.2)*Box(.2,1.4,.4)+Pos(0,0,.46)*Box(.92,1.4,.1)-extrude(Sketch()+[Pos(x,y)*Circle(.085) for x in(-.75,.75) for y in(-.5,.5)],2,both=True)
def cube(): return chamfer(Box(1.1,1.1,1.1).edges(),.06)
def star():
    p=[((.95 if k%2==0 else .42)*math.sin(k*math.pi/5),(.95 if k%2==0 else .42)*math.cos(k*math.pi/5)) for k in range(10)]; return extrude(make_face(Polyline(*p,close=True)),.12)
