"""1.1 gear train. Build order follows the PLTW/VEX guide in myPLTW; words and models are ours."""
import sys,json,math,os; sys.path.insert(0,os.path.dirname(__file__))
from parts import *
H=os.path.dirname(os.path.abspath(__file__)); OUT=H+'/../../docs/models/'
SH={'plate':(plate(16,4),C['steel'],'Flat plate, 4 × 16'),'g60':(gear(60),C['red'],'60-tooth gear'),'g48':(gear(48),C['red'],'48-tooth gear'),'bear':(bearing(),C['black'],'Bearing flat'),'ret':(retainer(),C['black'],'Standoff retainer'),
 's1':(screw(1.0),C['zinc'],'Screw, 1 inch'),'s38':(screw(.375),C['zinc'],'Screw, 3/8 inch'),'nut':(nut(),C['zinc'],'Nut'),'sh3':(shaft(3),C['zinc'],'Drive shaft, 3 inch'),'sh4':(shaft(4),C['zinc'],'Drive shaft, 4 inch'),'col':(collar(),C['black'],'Rubber shaft collar'),'sp':(spacer(),C['black'],'Spacer, 1/8 inch'),'ad':(adapter(),C['zinc'],'Shaft adapter'),'cr':(crank(),C['green'],'Hand crank')}
M=(.25,.25); R=(2.5,0); L=(-2.0,0); I=[]
def add(p,x,y,z,step,ex,rz=0,flip=0,g=None): I.append(dict(p=p,x=x,y=y,z=z,rz=rz,flip=flip,s=step,e=ex,g=g))
F=.032; add('plate',0,0,0,1,0)
add('bear',M[0],M[1]-.5,F,1,1.0,90)
for y in(-.25,-.75): add('s1',M[0],y,F+.19,1,2.2); add('nut',M[0],y,-F-.12,1,-1.2)
add('ret',M[0],M[1],-F,2,-1.0,180,1); add('s38',M[0]-.5,M[1],F,2,1.3); add('nut',M[0]-.5,M[1],-F-.12-.12,2,-1.9)
def axle(c,sh,L0,gr,step,g,k=1.0):
    add(sh,*c,L0/2-1.2,step,-3.2*k,0,0,g); add('col',*c,-.62,step,-5.2*k,0,0,g); add('sp',*c,F+.19,step,.7*k,0,0,g); add(gr,*c,F+.19+.125+.25,step,1.7*k,0,0,g); add('ad',*c,F+.19+.125+.25,step,3.0*k,0,0,g); add('col',*c,F+.19+.125+.5,step,3.9*k,0,0,g)
axle(M,'sh3',3,'g60',3,'m')
add('cr',*M,1.14,4,1.5,0,0,'m'); I[-1]['mv']=1; add('col',*M,1.43,4,3.6,0,0,'m'); I[-1]['mv']=1
for c in(L,R):
    add('bear',*c,F,5,1.0)
    for d in(-.5,.5): add('s1',c[0]+d,c[1],F+.19,5,2.2); add('nut',c[0]+d,c[1],-F-.12-(.12 if 0 else 0),5,-1.2)
axle(L,'sh4',4,'g48',6,'l'); axle(R,'sh4',4,'g48',6,'r')
def phase(c): f=math.atan2(c[1]-M[1],c[0]-M[0]); return f+math.pi+math.pi/48+f*60/48   # outer angle = phase - 1.25*crank angle
data=dict(parts={},items=I,ph=dict(l=phase(L),r=phase(R)),ax=dict(m=M,l=L,r=R),ratio=1.25)
for k,(s,col,name) in SH.items():
    v,t=s.tessellate(.008,.35); data['parts'][k]=dict(n=name,c=col,v=[round(q,4) for p in v for q in (p.X,p.Y,p.Z)],i=[q for x in t for q in x])
kids=[]
for n,i in enumerate(I):
    s,col,name=SH[i['p']]; loc=Pos(i['x'],i['y'],i['z'])*Rot(0,180 if i['flip'] else 0,i['rz']); T=loc.wrapped.Transformation(); i['t']=[round(T.Value(r,c),4) for r in(1,2,3) for c in(1,2,3,4)]
    if i['g'] in('l','r'): loc=loc*Rot(0,0,math.degrees(data['ph'][i['g']]))
    o=s.moved(loc); o.label=f'{name} {n+1}'; o.color=Color(col); kids.append(o)
for i in I: [i.pop(q) for q in('x','y','z','rz','flip')]
json.dump(data,open(OUT+'a1-1.json','w'),separators=(',',':'))
export_step(Compound(label='1.1 Gear Train',children=kids),OUT+'a1-1-gear-train.step',unit=Unit.IN)
bb=Compound(children=kids).bounding_box(); print(len(I),'pieces',bb.size,{k:len(p['i'])//3 for k,p in data['parts'].items()},[os.path.getsize(OUT+f)//1024 for f in('a1-1.json','a1-1-gear-train.step')],'KB; center distance',round(math.dist(M,R),3),'pitch radii',(60+48)/48)
