"""1.1 gear train made from VEX Robotics' own STEP parts, used with permission (the teacher, Dec 25, 2026). Credit VEX on every page that shows them.
The STEP files are NOT in this repo and must never be added: keep them in a folder and set VEXCAD. Only the drawing data goes to docs/models/g1-1.json."""
import os,json,math,sys,numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from build123d import *; import fast_simplification as fs
from parts import plate
RAW=os.environ.get('VEXCAD','/home/claude/vexcad/raw')+'/'; OUT=os.path.dirname(os.path.abspath(__file__))+'/../../docs/models/g1-1.json'
N={'plate16':('Flat plate, 4 × 16','#AEB6C0',0),'bear':('Low profile bearing flat','#23262B',2600),'ret':('Standoff retainer with bearing flat','#23262B',3200),'s1':('Star screw, 1 inch','#D5DAE0',1100),'s38':('Star screw, 3/8 inch','#D5DAE0',1100),'nut':('Low profile nut','#D5DAE0',0),'sh3':('Drive shaft, 3 inch','#D5DAE0',0),'sh4':('Drive shaft, 4 inch','#D5DAE0',0),'col':('Rubber shaft collar','#23262B',0),'sp':('Click-on spacer, 1/8 inch','#23262B',0),'g60':('60-tooth gear','#D3202E',15000),'g48':('48-tooth gear','#D3202E',12000),'ad':('Shaft adapter','#D5DAE0',0),'cr':('Hand crank','#1F6B4A',3600)}
def mesh(k,target):
    if k=='plate16': v,t=plate(16,4).tessellate(.01,.4); return [[p.X,p.Y,p.Z] for p in v],[list(x) for x in t]
    V=[];T=[]
    for s in import_step(RAW+k+'.step').solids():
        v,t=s.tessellate(.12,.45); a=np.array([[p.X,p.Y,p.Z] for p in v])/25.4; u,ix=np.unique(np.round(a,4),axis=0,return_inverse=True); f=ix.reshape(-1)[np.array(t)]; f=f[(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])]
        T.append(f+sum(map(len,V))); V.append(u)
    V=np.vstack(V); T=np.vstack(T)
    if target and len(T)>target: V,T=fs.simplify(V.astype('float32'),T.astype('int32'),target_count=target,agg=3)
    return V.tolist(),T.tolist()
M=(.25,.25);R=(2.5,0);L=(-2.0,0);F=.03125; B=F+.25; ZG=B+.125+.25; Y=Rot(90,0,0) # Y: the part's own y axis points to the front
def rz(c): # turns a 48-tooth gear so its teeth sit between the 60-tooth gear's teeth
    a=math.degrees(math.atan2(c[1]-M[1],c[0]-M[0])); f=((a+3)/6)%1; return (a+180+3.75-7.5*(.5-f))%7.5
I=[]
def add(p,loc,s,e=(0,0,0),g=None,**k):
    t=loc.wrapped.Transformation(); I.append(dict(p=p,s=s,e=list(e),g=g,t=[round(t.Value(r,c),5) for r in(1,2,3) for c in(1,2,3,4)],**k)); return I[-1]
def nutz(pocket): return -F-(.154 if pocket else .094)
def axle(c,sh,back,L_,gr,st,g,r=0):
    q=lambda z:Pos(*c,z)*Rot(0,0,r)
    add(sh,q(back+L_/2),st,(0,0,-1.8),g); add('col',q(-F-.248-.125)*Y,st,(0,0,-2.9),g); add('sp',q(B+.0625)*Rot(0,0,180-r)*Y,st,(0,.8,0),g); add(gr,q(ZG),st,(0,0,.95),g); add('ad',q(ZG),st,(0,0,1.65),g); add('col',q(ZG+.375)*Y,st,(0,0,2.15),g)
def build():
    add('plate16',Pos(0,0,0),1); add('bear',Pos(M[0],M[1]-.5,F)*Rot(0,0,90)*Y,1,(0,0,.55))
    for y in(-.25,-.75): add('s1',Pos(M[0],y,B)*Y,1,(0,0,1.2)); add('nut',Pos(M[0],y,nutz(0))*Y,1,(0,0,-.7))
    add('ret',Pos(M[0]-.75,M[1],-F)*Y,2,(0,0,-.55)); add('s38',Pos(M[0]-.5,M[1],F)*Y,2,(0,0,.7)); add('nut',Pos(M[0]-.5,M[1],nutz(1))*Y,2,(0,0,-1.05))
    axle(M,'sh3',-1.155,3,'g60',3,'m')
    zc=ZG+.5+.15
    for p,z,e in(('cr',zc,.8),('col',zc+.275,2.0)):
        i=add(p,Pos(*M,z)*Rot(0,0,90)*Y,4,(0,0,e),'m'); t=(Pos(*R,z)*Rot(0,0,rz(R)+90)*Y).wrapped.Transformation(); i['mv']=1; i['t2']=[round(t.Value(r,c),5) for r in(1,2,3) for c in(1,2,3,4)]
    for c,s in((L,1),(R,-1)):
        add('bear',Pos(*c,F)*Y,5,(0,0,.55)); add('ret',(Pos(c[0]-.75,c[1],-F) if s<0 else Pos(c[0]+.75,c[1],-F)*Rot(0,0,180))*Y,5,(0,0,-.55))
        for d in(-.5,.5): add('s1',Pos(c[0]+d,c[1],B)*Y,5,(0,0,1.2)); add('nut',Pos(c[0]+d,c[1],nutz(d==.5*s))*Y,5,(0,0,-.7))
    axle(L,'sh4',-1.779,3.93,'g48',6,'l',rz(L)); axle(R,'sh4',-1.779,3.93,'g48',6,'r',rz(R))
if __name__=='__main__':
    build(); P={}
    for k,(n,c,t) in N.items(): v,f=mesh(k,t); P[k]=dict(n=n,c=c,v=[round(q,3 if k!='g60' and k!='g48' else 3) for p in v for q in p],i=[q for x in f for q in x]); print(k,len(f),'triangles')
    g=lambda o,r:dict(o=[*o,0],a=[0,0,1],r=r)
    json.dump(dict(parts=P,items=I,groups=dict(m=g(M,1.0),l=g(L,-1.25),r=g(R,-1.25)),view=dict(c=[.2,.1,.3],r=4.4,d=[-7.5,5.2,14]),alt=dict(g='r',k=-.8),edge=34),open(OUT,'w'),separators=(',',':')); print(len(I),'items',os.path.getsize(OUT)//1024,'KB')
