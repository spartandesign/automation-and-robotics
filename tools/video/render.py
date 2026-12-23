import sys,json,subprocess,base64,os
from playwright.sync_api import sync_playwright
name,mode=sys.argv[1],sys.argv[2]; here=os.path.dirname(os.path.abspath(__file__)); FPS=20
meta=open(f'/tmp/vid/{name}.json').read(); rd=lambda p:open(os.path.join(here,p)).read()
html=f'<canvas id=c width=1280 height=720></canvas><script>var META={meta};{rd("../../docs/mech.js")}</script><script>{rd("stage.js")}</script><script>{rd(name+".js")}</script>'
T=json.loads(meta)
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1280,'height':720}); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.set_content(html); g.wait_for_timeout(300)
    f=lambda t:base64.b64decode(g.evaluate(f'frame({t})').split(',')[1])
    if er: print(er); sys.exit(1)
    if mode=='test':
        for k,s in enumerate(T['segs']): open(f'/tmp/vid/{name}_{k:02}.jpg','wb').write(f(s['start']+min(s['dur']*.8,s['dur']-.1)))
    else:
        out=os.path.join(here,'../../docs/media',name)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-i',f'/tmp/vid/{name}.wav','-c:v','libx264','-preset','medium','-crf','23','-tune','animation','-pix_fmt','yuv420p','-r',str(FPS),'-af','loudnorm=I=-16:TP=-1.5','-ar','48000','-c:a','aac','-b:a','112k','-movflags','+faststart','-t',str(T['total']),out+'.mp4'],stdin=subprocess.PIPE)
        for i in range(int(T['total']*FPS)): ff.stdin.write(f(i/FPS))
        ff.stdin.close(); ff.wait(); open(out+'-poster.jpg','wb').write(f(float(sys.argv[3])))
    b.close()
