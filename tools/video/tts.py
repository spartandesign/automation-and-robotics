"""python3 tts.py [name...] : speaks every script in scripts.py, writes timing + scene JSON here and the wav to /tmp/vid"""
import sys,json,re,os,numpy as np,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scripts import V
from vr_scripts import V as VR; V={**V,**VR}
from kokoro_onnx import Kokoro
T='/home/claude/work/tts/'; k=Kokoro(T+'kokoro-v1.0.onnx',T+'voices-v1.0.bin'); H=os.path.dirname(os.path.abspath(__file__)); os.makedirs('/tmp/vid',exist_ok=True)
N='zero one two three four five six seven eight nine'.split()
SUB=[(r'\bA(\d)_?(\d)_?(\w+)',lambda m:f'A {N[int(m[1])]} {N[int(m[2])]}, '+re.sub(r'(?<=[a-z])(?=[A-Z])',' ',m[3])),(r'\b([12])\.([1-9])\b',lambda m:f'{N[int(m[1])]} point {N[int(m[2])]}'),(r'vr\.vex\.com','V R dot vex dot com'),(r'\bVR\b','V R'),(r'FrontEye','Front Eye'),(r'VEXcode','VEX code'),(r'myPLTW','my P L T W'),(r'3-Wire','three wire'),(r'\bLEDA\b','L E D A'),(r'\bLED\b','L E D'),(r'Res-Q-Bot','Rescue Bot'),(r'FirstMotor','First Motor'),(r'Motor1','Motor one'),(r'Optical2','Optical two'),(r'BumperA','Bumper A'),(r'\bPort (\d)',lambda m:'Port '+N[int(m[1])]),(r'\bPDF\b','P D F'),(r'\brpm\b','R P M'),(r'\b0204\b','zero two zero four'),(r'°',' degrees')]
def say(s):
    for a,b in SUB: s=re.sub(a,b,s)
    return s
for name in (sys.argv[1:] or V):
    v=V[name]; t=.5; au=[np.zeros(12000,'float32')]; meta=[]; ops=[]; scenes=[]; n=0
    for sc in v['scenes']:
        ids=[]
        for g in sc['segs']:
            cap,pad,op=g; id=f's{n}'; n+=1; ids.append(id)
            a,r=k.create(say(cap),voice='af_heart',speed=v.get('speed',.95)); a=a.astype('float32'); nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-1200):nz[-1]+3000]; L=len(a)/r
            need=max([o.get('o',0)+o.get('len',0) for o in (op or [])]+[0]); pad=max(pad,need-L+.25)
            meta.append(dict(id=id,cap=cap,start=round(t,3),dur=round(L+pad,3))); m=int(pad*r); au+=[a,np.zeros(m,'float32')]; t+=(len(a)+m)/r
            for o in op or []: ops.append(dict(o,id=id))
        scenes.append({**{q:w for q,w in sc.items() if q!='segs'},'ids':ids})
    for o in ops:
        if o['op']=='check': o['ids']=[x for x in next(s['ids'] for s in scenes if o['id'] in s['ids']) if x!=o['id']]
    x=np.concatenate(au); sf.write(f'/tmp/vid/{name}.wav',x*.9/abs(x).max(),24000)
    json.dump(dict(total=round(t,3),segs=meta,spec={**{q:w for q,w in v.items() if q!='scenes'},'scenes':scenes,'ops':ops}),open(f'{H}/{name}.json','w'),ensure_ascii=False); print(name,round(t,1),flush=True)
