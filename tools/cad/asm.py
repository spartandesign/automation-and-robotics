"""Collects placed parts, then writes the viewer model (JSON) and a CAD file (STEP). Axes: x right, y up, z toward you. Inches."""
import json,math,os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from parts import *
OUT=os.path.dirname(os.path.abspath(__file__))+'/../../docs/models/'
_c={}
STD={'plate16':(lambda:plate(16,4),'steel','Flat plate, 4 × 16'),'g60':(lambda:gear(60),'red','60-tooth gear'),'g48':(lambda:gear(48),'red','48-tooth gear'),'bear':(bearing,'black','Bearing flat'),'ret':(retainer,'black','Standoff retainer (1 post)'),'ret4':(retainer4,'black','Standoff retainer (4 post)'),'s1':(lambda:screw(1.0),'zinc','Screw, 1 inch'),'s38':(lambda:screw(.375),'zinc','Screw, 3/8 inch'),'s25':(lambda:screw(.25),'zinc','Screw, 1/4 inch'),'nut':(nut,'zinc','Nut'),'sh3':(lambda:shaft(3),'zinc','Drive shaft, 3 inch'),'sh4':(lambda:shaft(4),'zinc','Drive shaft, 4 inch'),'sh12':(lambda:shaft(12),'zinc','Drive shaft, 12 inch'),'col':(collar,'black','Rubber shaft collar'),'sp':(spacer,'black','Spacer, 1/8 inch'),'sp25':(spacer25,'black','Click-on spacer, 1/4 inch'),'ad':(adapter,'zinc','Shaft adapter'),'cr':(crank,'green','Hand crank'),
 'motor':(motor,'black','Smart Motor (5.5W)'),'motor11':(lambda:motor(2.2,2.8,1.2,.2),'black','Smart Motor (11W)'),'tire':(tire,'tire','Tire, 2.75 inch'),'hub':(hub,'black','Wheel hub'),'gus':(gusset90,'steel','90-degree gusset'),'bmount':(brainmount,'steel','Brain mounting bracket'),'brain':(brain,'black','EXP Brain'),'btop':(braintop,'gray','EXP Brain'),'bscr':(screen,'screen','Brain screen'),'bbtn':(button,'black','Brain buttons'),'batt':(battery,'gray','EXP Battery'),
 'bb':(bumperbase,'black','Bumper switch'),'br':(bumperring,'red','Bumper switch'),'bt':(bumperbtn,'black','Bumper switch button'),'ub':(ubracket,'steel','Winch bracket'),'b32':(lambda:bevel(32,1/3,.1),'green','32-tooth bevel gear'),'b16':(lambda:bevel(16,2/3,.35),'green','16-tooth bevel gear'),'plate25':(lambda:plate(25,5),'steel','Steel plate, 5 × 25'),'plate15':(lambda:plate(5,15),'steel','Steel plate, 5 × 15'),'plate5':(lambda:plate(5,5),'steel','Steel plate, 5 × 5'),'yoke':(yoke,'zinc','Universal joint'),'ujc':(lambda:Box(.13,.13,.13),'gray','Universal joint pivot'),'cam':(dropcam,'green','Drop-off cam'),'camr':(dropcam,'red','Drop-off cam'),'stand':(stand,'steel','Angle gusset'),
 'fol':(follower,'red','Cam follower'),'rol':(roller,'black','Follower wheel'),'fbr':(fbracket,'gray','Follower mounting bracket'),'cube':(cube,'blue','Cube'),'star':(star,'yellow','Decoration')}
def shp(k): 
    if k not in _c: _c[k]=STD[k][0]()
    return _c[k]
class Asm:
    def __init__(s,name,title): s.n=name; s.title=title; s.items=[]; s.groups={}; s.extra={}; s.own={}
    def group(s,k,o,a,r=1.0,**kw): s.groups[k]=dict(o=list(o),a=list(a),r=r,**kw)
    def part(s,k,shape,color,name): s.own[k]=(shape,C.get(color,color),name)
    def add(s,p,loc,step,e=(0,0,0),g=None,**kw): s.items.append(dict(p=p,loc=loc,s=step,e=[round(x,3) for x in e],g=g,**kw)); return s.items[-1]
    def screwset(s,kind,x,y,front,back,step,e1=1.2,e2=.7): # screw from the front (z=front), nut on the back (z=back)
        s.add(kind,Pos(x,y,front),step,(0,0,e1)); s.add('nut',Pos(x,y,back-.12),step,(0,0,-e2))
    def get(s,p): return s.own[p] if p in s.own else (shp(p),C[STD[p][1]],STD[p][2])
    def write(s,view,tol=.01):
        D=dict(parts={},items=[],groups=s.groups,view=view,**s.extra); kids=[]
        for n,i in enumerate(s.items):
            sh,col,nm=s.get(i['p'])
            if i['p'] not in D['parts']: v,t=sh.tessellate(tol,.4); D['parts'][i['p']]=dict(n=nm,c=col,v=[round(q,3) for p in v for q in(p.X,p.Y,p.Z)],i=[q for x in t for q in x])
            T=i['loc'].wrapped.Transformation(); J={k:w for k,w in i.items() if k!='loc'}; J['t']=[round(T.Value(r,c),5) for r in(1,2,3) for c in(1,2,3,4)]; D['items'].append(J)
            o=sh.moved(i['loc']); o.label=f'{nm} {n+1}'; o.color=Color(col)
            if not i.get('out') and not i.get('act'): kids.append(o)
        json.dump(D,open(OUT+s.n+'.json','w'),separators=(',',':')); f=f'{OUT}{s.n}-{s.title}.step'; export_step(Compound(label=s.title,children=kids),f,unit=Unit.IN)
        b=Compound(children=kids).bounding_box(); print(s.n,len(kids),'pieces; box',[round(x,1) for x in(*b.min,*b.max)],os.path.getsize(OUT+s.n+'.json')//1024,'KB json',round(os.path.getsize(f)/1e6,1),'MB step',flush=True)
