import sys,json,importlib,numpy as np,soundfile as sf,os
from kokoro_onnx import Kokoro
T='/home/claude/work/tts/'; k=Kokoro(T+'kokoro-v1.0.onnx',T+'voices-v1.0.bin'); sys.path.insert(0,os.path.dirname(__file__))
mod=importlib.import_module(sys.argv[1]); out='/tmp/vid'; os.makedirs(out,exist_ok=True)
for name,segs in mod.VIDEOS.items():
    t=.5; au=[np.zeros(12000,'float32')]; meta=[]
    for i,(id,cap,say,pad) in enumerate(segs):
        a,r=k.create(say or cap,voice='af_heart',speed=.95); a=a.astype('float32'); nz=np.where(abs(a)>.01)[0]; a=a[max(0,nz[0]-1200):nz[-1]+3000]
        d=len(a)/r+pad; meta.append(dict(id=id,cap=cap,start=round(t,3),dur=round(d,3))); au+=[a,np.zeros(int(pad*r),'float32')]; t+=len(a)/r+int(pad*r)/r
    x=np.concatenate(au); sf.write(f'{out}/{name}.wav',x*.9/abs(x).max(),24000); json.dump(dict(total=t,segs=meta),open(f'{out}/{name}.json','w'),ensure_ascii=False); print(name,round(t,1))
