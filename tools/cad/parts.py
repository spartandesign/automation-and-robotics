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
def retainer():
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
