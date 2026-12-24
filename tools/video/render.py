"""python3 render.py <name> test|full"""
import sys,json,subprocess,base64,os
from playwright.sync_api import sync_playwright
name,mode=sys.argv[1],sys.argv[2]; here=os.path.dirname(os.path.abspath(__file__)); FPS=20; rd=lambda p:open(os.path.join(here,p)).read()
T=json.load(open(f'{here}/{name}.json')); spec=T.get('spec'); eng='walk.js' if 'walkthrough' in name else 'cast.js'; real='a' in name[:1] and 'screencast' in name; vr=name[:3]=='vr-'
if real: from vexmap import prep; prep(spec)
if vr: # real VEXcode VR screens
    eng='vr.js'; spec['img']={f[:-4]:'data:image/png;base64,'+base64.b64encode(open(f'{here}/vr/{f}','rb').read()).decode() for f in os.listdir(here+'/vr') if f[:-4] in {'bot',spec['first']}|{o.get('n') for o in spec['ops']}|{o.get('src') for o in spec['ops']}}
if not spec: eng=name+'.js'
html=f'<canvas id=c width=1280 height=720></canvas><script>var META={json.dumps(T)},SPEC=META.spec;{rd("../../docs/mech.js")}</script><script>{rd("stage.js")}</script><script>{rd(eng)}</script>'+(f'<script>{rd("real.js")}</script>' if real else '')
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1280,'height':720}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.set_content(html); g.wait_for_timeout(300)
    if real or vr: g.evaluate('ready.then(()=>1)')
    f=lambda t:base64.b64decode(g.evaluate(f'frame({t})').split(',')[1])
    if er: print(name,er); sys.exit(1)
    if mode=='test':
        for k,s in enumerate(T['segs']): open(f'/tmp/vid/{name}_{k:02}.jpg','wb').write(f(s['start']+max(.1,s['dur']-.25)))
    elif mode=='steps': # step pictures for the page
        import io; from PIL import Image
        for j in range(g.evaluate('ops.length')):
            u=g.evaluate(f'still({j})')
            if u: Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').save(os.path.join(here,'../../docs/media/steps',f'{name[:4]}-{j}.webp'),quality=82,method=6)
    else:
        out=os.path.join(here,'../../docs/media',name)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-i',f'/tmp/vid/{name}.wav','-c:v','libx264','-preset','fast','-crf','26' if real or vr else '24','-tune','animation','-pix_fmt','yuv420p','-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:a','aac','-b:a','96k','-movflags','+faststart','-t',str(T['total']),out+'.mp4'],stdin=subprocess.PIPE)
        for i in range(int(T['total']*FPS)): ff.stdin.write(f(i/FPS))
        ff.stdin.close(); assert ff.wait()==0; open(out+'-poster.jpg','wb').write(f(T['segs'][0]['start']+1.5 if 'walk' in name else T.get('spec',{}).get('poster',T['total']*.55))); print('done',name,flush=True)
    b.close()
