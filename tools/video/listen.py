"""Speaks a short read-aloud for each activity page: docs/media/<slug>-listen.mp3"""
import sys,os,re,json,html,subprocess,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/..']
os.environ['NO_V']='1'
from build import C,SUM,A,CAPSTONE,K,P
from pilot import V
only=set(sys.argv[1:])
def txt(b):
    b=re.sub(r'<div class="(tw|tablewrap|code|sim|calc|cmp)".*?</div>(?=<|$)|<table.*?</table>|<svg.*?</svg>|<p class="cap">.*?</p>|<select.*?</select>|<label.*?</label>|<div class="code".*?</p>','',b,flags=re.S)
    out=[re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',x))).strip() for x in re.findall(r'<(?:p|li)[^>]*>(.*?)</(?:p|li)>',b,re.S)]
    return [x for x in out if x!='Press Run to start.' and len(x)>14 and ':' not in x[-2:]]
def script(a):
    g=a['slug']; o=[f"Activity {a['id']}. {a['title']}." if g[0]=='a' else f"{'Problem' if g=='p3-1' else 'Project'} {a['id']}. {a['title']}.",a['goal'],SUM[g],'Here are your goals.']+[x for x in K[g]['goals']]
    for x in C[g]: o+=[x['h'].rstrip('?.')+('?' if x['h'].endswith('?') else '.')]+txt(x['b'])+([re.sub('<[^>]+>','',x['fix'])] if x['fix'] else [])
    w=V.get(g+'-walkthrough'); rec=P[g].get('recap') or [q[0] for q in next(s for s in w['scenes'] if s['h']=='Recap')['segs'][1:]]
    return o+['To recap.']+rec+['Now watch the video, and then do the practice tool on this page.']
if __name__=='__main__':
    from kokoro_onnx import Kokoro
    import importlib; T='/home/claude/work/tts/'; k=Kokoro(T+'kokoro-v1.0.onnx',T+'voices-v1.0.bin')
    src=open(H+'/tts.py').read(); ns={'re':re}; exec(src[src.index("N='zero"):src.index('for name in')],ns); say=ns['say']
    f=H+'/listen.json'; M=json.load(open(f)) if os.path.exists(f) else {}
    for a in A+[CAPSTONE]:
        g=a['slug']
        if only and g not in only: continue
        au=[np.zeros(9000,'float32')]
        for x in script(a):
            y,r=k.create(say(x).replace(' : ',' to ').replace('→','to').replace('÷','divided by').replace('✔','check mark'),voice='af_heart',speed=.93); y=y.astype('float32'); nz=np.where(abs(y)>.01)[0]; au+=[y[max(0,nz[0]-900):nz[-1]+2500],np.zeros(int(.38*r),'float32')]
        z=np.concatenate(au); sf.write(f'/tmp/vid/{g}-listen.wav',z*.9/abs(z).max(),24000); out=f'{H}/../../docs/media/{g}-listen.mp3'
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'/tmp/vid/{g}-listen.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','24000','-ac','1','-b:a','56k',out],check=True)
        M=json.load(open(f)) if os.path.exists(f) else M; M[g]=max(1,round(len(z)/24000/60)); json.dump(M,open(f,'w')); print(g,round(len(z)/24000),flush=True)
