"""Animated build guides. Words, order and timing for each step. Pictures: python3 cad/shots.py  Voice: python3 buildguide.py voice
Track for one part: [start, end, from z, to z, (z in the printed picture or None), turns]. z is the distance from where the part ends up; + is the front."""
import json,html
F=.032
def tr(a,b,z0,z1=0,x=None,turn=0): return [a,b,z0,z1]+([x] if x is not None or turn else [])+([turn] if turn else [])
FR=dict(c=[0,0,.2],r=3.9,d=[-7,4.6,12]); BK=dict(c=[0,0,-.1],r=3.9,d=[-7,4.6,-12])
def near(x,y,r,s=1): return dict(c=[x,y,.1*s],r=r,d=[-7,4.6,12*s])
def scr(i,a,z=1.7): return dict(i=i,k=[tr(a,a+1.0,z,0,None,3)])
def nut(i,a,z=-1.3,x=None): return dict(i=i,k=[tr(a,a+1.0,z,0,x,-3)])
def one(i,a,z,x=None): return dict(i=i,k=[tr(a,a+.9,z,0,x)])
def snap(i,a): return dict(i=i,k=[tr(a,a+.9,1.3,0,.75)],d=[0,1,0]) # clicks on from above
def side(o,x,d): # bearing, retainer, two screws, two nuts. o: first item number, d: +1 retainer points right
    inn,out=((o+4,o+5),(o+2,o+3)) if d>0 else ((o+2,o+3),(o+4,o+5))
    return dict(a=[one(o,.5,1.3,.5),scr(o+2,1.5),scr(o+4,2.1),dict(i=o+1,k=[tr(4.3,5.2,-1.3,0,-.75)]),nut(inn[1],5.4,-1.4,-1.5),nut(out[1],6.1,-1.4,-.8)],v=[[0,near(x,0,2.5)],[3.3,near(x,0,2.5,-1)]],ringOff=1.3,pv=[near(x,0,2.5),near(x,0,2.5,-1)])
def axle(o,x): return dict(a=[dict(i=o+1,k=[tr(.5,1.3,-4.6,-3.4,-3.6),tr(1.6,2.8,-3.4)]),dict(i=o,k=[tr(.2,.3,-3.4,-3.4,-2.6),tr(1.6,2.8,-3.4)]),snap(o+2,4.1),one(o+3,5.1,2.6,1.4),one(o+4,6.2,2.8,2.4),one(o+5,7.2,3.0,3.1)],v=[[0,near(x,0,3.4,-1)],[2.9,near(x,0,3.2)]],pv=[near(x,0,3),near(x,0,3,-1)])
S=[
 dict(h='Find the first two holes',t='Hold the plate so it’s long from left to right. Find the bottom row of holes. Count <b>9 holes from the left</b>. Your first screw goes there. The second one goes in the hole right above it.',ok='You have a finger on hole 9.',parts=[('plate16',1,'flat plate, 4 × 16')],a=[dict(i=0,k=[tr(0,.3,0)])],min=3.4,v=[[0,dict(c=[0,0,0],r=3.4,d=[-1.5,-1.2,12])]],count=[dict(n=str(k+1),p=[-3.75+.5*k,-.75,.12],big=k==8) for k in range(9)],ring=[[.25,-.25,.06]]),
 dict(h='Add the front bearing',t='Hold a bearing flat upright on the front. Push <b>two 1-inch screws</b> through its <b>bottom two holes</b> and the plate. Put a nut on each screw in the back. Leave the top hole open.',ok='The bearing doesn’t move, and its top hole is open.',parts=[('bear',1,'bearing flat'),('s1',2,'screw, 1 inch'),('nut',2,'nut')],a=[one(1,.5,1.3,.5),scr(2,1.5),scr(4,2.1),nut(3,4.3),nut(5,5.0)],v=[[0,near(.25,0,2.3)],[3.3,near(.25,0,2.3,-1)]],ring=[[.25,-.25,.06],[.25,-.75,.06]],ringOff=1.3,pv=[near(.25,0,2),near(.25,0,2,-1)]),
 dict(h='Add the back retainer',zoom=1.5,t='Turn the plate around. The standoff retainer goes on the back. Its <b>end hole</b> lines up with the open bearing hole, and its <b>small square peg</b> fits in a plate hole. Set a nut in the six-sided pocket in the middle. Put the <b>3/8-inch screw</b> in from the front, and tighten it.',ok='Look through the shaft hole. You can see all the way through.',parts=[('ret',1,'standoff retainer'),('s38',1,'screw, 3/8 inch'),('nut',1,'nut')],a=[dict(i=6,k=[tr(.9,1.8,-1.3,0,-.7)]),nut(8,2.0,-1.4,-1.5),dict(i=7,k=[tr(4.4,5.4,1.5,0,None,2)])],v=[[0,near(.1,0,2.2,-1)],[3.3,near(.1,0,2.2)]],pv=[near(.1,0,2,-1),near(.1,0,2)]),
 dict(h='Slide in the shaft',zoom=1.7,t='Push a rubber collar onto the <b>3-inch shaft</b>. Leave about 5/8 inch of shaft past the collar. From the <b>back</b>, slide the shaft through the retainer, the plate, and the bearing.',ok='The shaft turns easily when you spin it with your fingers.',parts=[('sh3',1,'drive shaft, 3 inch'),('col',1,'rubber shaft collar')],a=[dict(i=10,k=[tr(.8,1.6,-4.4,-3.2,-3.2),tr(1.9,3.1,-3.2)]),dict(i=9,k=[tr(.2,.3,-3.2,-3.2,-2.2),tr(1.9,3.1,-3.2)])],v=[[0,near(.25,0,3.2,-1)],[3.3,near(.25,0,2.6)]]),
 dict(h='Add the big gear',t='Go to the front. Click the <b>1/8-inch spacer</b> onto the shaft, right against the bearing. Then slide on the <b>60-tooth gear</b>. The spacer keeps the gear from rubbing on the bearing.',ok='There’s a small gap between the gear and the screws.',parts=[('sp',1,'click-on spacer, 1/8 inch'),('g60',1,'60-tooth gear')],a=[snap(11,.5),one(12,1.6,2.8,2.5)],v=[[0,near(.25,.1,3.0)]]),
 dict(h='Lock the gear to the shaft',zoom=2.1,t='The gear’s hole is bigger than the shaft. Push the <b>shaft adapter</b> into the square hole so it fits. Then push a <b>collar</b> against it.',ok='Turn the shaft. The gear turns with it.',parts=[('ad',1,'shaft adapter'),('col',1,'rubber shaft collar')],a=[one(13,.5,2.4,1.5),one(14,1.6,2.6,2.3)],v=[[0,near(.25,.1,2.8)]]),
 dict(h='Add the hand crank',t='Push the <b>hand crank</b> onto the end of the shaft. Hold it on with one more <b>collar</b>.',ok='The crank feels tight on the shaft.',parts=[('cr',1,'hand crank'),('col',1,'rubber shaft collar')],a=[one(15,.5,2.4,1.3),one(16,1.6,2.8,2.4)],v=[[0,near(.25,.1,3.0)]]),
 dict(h='Test build 1',t='Turn the crank slowly. The crank is your <b>input</b>, and the gear moves with it. If it sticks, loosen the collars a little.',ok='The gear makes one full turn without rubbing.',parts=[],a=[],spin=1,min=.6,v=[[0,near(.25,.1,3.0)]]),
 dict(h='Get the left side ready',t='Count <b>3 holes</b> from the left in the <b>middle row</b>. Put a bearing flat there, on its side. Its two screws go in holes 3 and 5. On the back, add a <b>retainer</b> that points toward the big gear. Then add the nuts.',ok='Hole 4 is open, and you can see through it.',parts=[('bear',1,'bearing flat'),('ret',1,'standoff retainer'),('s1',2,'screw, 1 inch'),('nut',2,'nut')],count=[dict(n=str(k+1),p=[-3.5+.5*k,0,.12],big=k in(2,4)) for k in range(5)],ring=[],**side(17,-2,1)),
 dict(h='Get the right side ready',t='Do the same on the right. In the <b>middle row</b>, the screws go in holes <b>2 and 4 from the right</b>. On the back, the retainer points toward the big gear again.',ok='Hole 3 from the right is open.',parts=[('bear',1,'bearing flat'),('ret',1,'standoff retainer'),('s1',2,'screw, 1 inch'),('nut',2,'nut')],count=[dict(n=str(k+1),p=[3.5-.5*k,0,.12],big=k in(1,3)) for k in range(4)],ring=[],**side(23,2.5,-1)),
 dict(h='Add the left gear',t='Push a collar onto a <b>4-inch shaft</b>, with about 1 1/4 inches of shaft past it. Slide it in from the back. On the front, click on a <b>spacer</b>. Then add a <b>48-tooth gear</b>, an <b>adapter</b>, and a <b>collar</b>. Turn the gear a little so its teeth fit between the big gear’s teeth.',ok='Turn the crank. The left gear moves.',parts=[('sh4',1,'drive shaft, 4 inch'),('col',2,'rubber shaft collar'),('sp',1,'click-on spacer, 1/8 inch'),('g48',1,'48-tooth gear'),('ad',1,'shaft adapter')],**axle(29,-1.4)),
 dict(h='Add the right gear',t='Do the same thing on the right side: shaft and collar from the back, then <b>spacer, gear, adapter, collar</b> on the front.',ok='Turn the crank. All three gears move.',parts=[('sh4',1,'drive shaft, 4 inch'),('col',2,'rubber shaft collar'),('sp',1,'click-on spacer, 1/8 inch'),('g48',1,'48-tooth gear'),('ad',1,'shaft adapter')],**axle(35,1.9)),
 dict(h='Test build 2',t='Turn the crank slowly. The two end gears are your <b>outputs</b>. Watch which way each one turns.',ok='Both end gears turn the opposite way from the big gear.',parts=[],a=[],spin=1,min=.6,v=[[0,dict(c=[.2,0,.3],r=4.3,d=[-5,4.2,14])]]),
]
PARTS=[('plate16',1,'Flat plate, 4 × 16'),('g60',1,'60-tooth gear'),('g48',2,'48-tooth gear'),('cr',1,'Hand crank'),('sh3',1,'Drive shaft, 3 inch'),('sh4',2,'Drive shaft, 4 inch'),('bear',3,'Bearing flat'),('ret',3,'Standoff retainer'),('ad',3,'Shaft adapter'),('sp',3,'Click-on spacer, 1/8 inch'),('col',7,'Rubber shaft collar'),('s1',6,'Screw, 1 inch'),('s38',1,'Screw, 3/8 inch'),('nut',7,'Nut')]
def pics(i): # [(file, label)]: two sides when parts go on both, or the finished step
    s=S[i]
    if s.get('pv'): a,b=('From the back','From the front') if s['pv'][0]['d'][2]<0 else ('From the front','From the back'); return [(f'step-{i+1:02d}',a),(f'step-{i+1:02d}b',b)]
    return [(f'step-{i+1:02d}','')]+([(f'done-{i+1:02d}','When it’s done')] if s['a'] and i else [])
G=dict(id='1.1',slug='a1-1',model='g1-1',file='build-1-1',title='Gear Train')
CREDIT='VEX EXP part models © VEX Robotics, used with permission. The pictures, animation, and steps were made for Mr. T’s class. This isn’t an official VEX or PLTW guide.'
def body():
    g=G; im=f'media/{g["file"]}/'; J=[dict(s) for s in S]; b=lambda k,t,c='',x='':f'<button type="button" class="sim__btn{c}" data-bg="{k}"{x}>{t}</button>'
    data=json.dumps(J,ensure_ascii=False).replace('</','<\\/')
    pl=''.join(f'<li><label><input type="checkbox"><img src="{im}{p}.jpg" alt="" width="240" height="180" loading="lazy"><span><b>{n}×</b> {t}</span></label></li>' for p,n,t in PARTS)
    al=''.join(f'<li class="bs" id="s{i+1}"><h3>Step {i+1}: {s["h"]}</h3><div class="bs__p{" two" if len(pics(i))>1 else ""}">'+''.join(f'<figure><img src="{im}{f}.jpg" alt="Step {i+1}: {html.escape(s["h"].lower())}. {l}" width="900" height="620" loading="lazy">'+(f'<figcaption>{l}</figcaption>' if l else '')+'</figure>' for f,l in pics(i))+'</div>'+(f'<p class="bs__n">{" · ".join(f"<b>{n}×</b> {t}" for _,n,t in s["parts"])}</p>' if s['parts'] else '')+f'<p>{s["t"]}</p><p class="bs__k"><b>☐ Check:</b> {s["ok"]}</p><p class="bs__w"><a href="#step-{i+1}" data-go="{i}">▶ Watch this step</a></p></li>' for i,s in enumerate(S))
    return f'''<article class="prose wrap bgpage"><p class="lede">Build the 1.1 gear train one step at a time. Watch a step, build it, check it, and then go on.</p>
<p class="bg__links"><a href="{g["slug"]}.html">← Back to Activity {g["id"]}</a> <a href="media/{g["file"]}/{g["file"]}.pdf" target="_blank" rel="noopener">🖨 Print the build sheet (PDF)</a></p>
<h2 id="parts">Get your parts</h2><p>Check off each part as you find it. Your part colors may be different. You also need the star key and a nut wrench from your kit.</p><ul class="bp">{pl}</ul>
<h2 id="build">Watch and build</h2>
<div class="bg" data-model="models/{g["model"]}.json" data-img="{im}" data-audio="{im}step-"><script type="application/json">{data}</script>
<div class="bg__top"><strong data-bg="n">Step 1 of {len(S)}</strong><span data-bg="h" class="bg__h"></span></div><div class="bg__view"><p>Loading the animation…</p></div>
<div class="bg__play">{b("play","▶ Play")}<input type="range" min="0" max="1000" value="0" data-bg="bar" aria-label="Move through this step">{b("slow","🐢 Slower",x=' aria-pressed="false"')}</div>
<div class="bg__parts"></div><p class="bg__t" aria-live="polite"></p><p class="bg__ok"></p>
<div class="bg__nav">{b("prev","← Back")}{b("next","Next step →"," sim__btn--go")}</div>
<div class="bg__dots" role="group" aria-label="Go to a step">{"".join(f'<button type="button" aria-label="Step {i+1}: {s["h"]}">{i+1}</button>' for i,s in enumerate(S))}</div>
<div class="bg__more">{b("voice","🔈 Read it to me",x=' aria-pressed="false"')}{b("home","Reset the view")}<span>Drag to turn it. Pinch to zoom.</span></div></div>
<h2 id="steps">All the steps in pictures</h2><p>Orange lines show where each part goes.</p><ol class="bsl">{al}</ol>
<h2 id="next">What’s next?</h2><p>Your gear train is built. Go back to <a href="{g["slug"]}.html">Activity {g["id"]}</a>, and follow the plan. Keep this build, because you’ll add a motor to it in 1.2.</p>
<p class="sources">{CREDIT}</p></article>'''
def pdfhtml():
    im=''; return f'''<!doctype html><meta charset="utf-8"><title>Activity {G["id"]} build sheet</title><style>@page{{size:letter;margin:.5in .55in .55in}}*{{box-sizing:border-box}}body{{font:12pt/1.35 Inter,Arial,sans-serif;color:#1a2433;margin:0}}h1{{font-size:22pt;color:#1F3864;margin:0;border-bottom:4px solid #C55A11;padding-bottom:6px}}.nm{{margin:10px 0 12px}}ul{{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);gap:8px}}ul li{{border:1px solid #CFE0F2;border-radius:8px;padding:6px;text-align:center;font-size:11pt}}ul img{{width:100%;display:block}}.first{{break-after:page}}.s{{break-inside:avoid;height:4.72in;border-top:2px solid #1F3864;padding-top:8px;margin-bottom:.14in;display:grid;grid-template-columns:1fr 1fr;gap:0 .2in;align-content:start}}.s h2{{grid-column:1/3;font-size:15pt;margin:0 0 4px;color:#1F3864}}.s img{{width:100%;display:block;border:1px solid #d8e0ea;border-radius:8px}}.w{{grid-column:1/3;margin-top:4px}}.s p{{margin:3px 0 6px}}p{{margin:0 0 8px}}.k{{background:#E2EFDA;border-radius:8px;padding:7px 10px}}.n{{font-size:11pt;color:#1F4D78}}.f{{font-size:10pt;color:#555}}</style>
<div class="first"><h1>Activity {G["id"]} build sheet: {G["title"]}</h1><p class="nm">Name: ______________________________ &nbsp; Team: ____________________</p><p><b>Get your parts.</b> Check off each one. You also need the star key and a nut wrench.</p><ul>'''+''.join(f'<li><img src="{p}.jpg">☐ <b>{n}×</b> {t}</li>' for p,n,t in PARTS)+f'''</ul><p class="f" style="margin-top:12px">{CREDIT} Watch the animated version: spartandesign.github.io/automation-and-robotics/{G["file"]}.html</p></div>'''+''.join(_ps(i,s) for i,s in enumerate(S))
def _ps(i,s):
    P=pics(i); f=''.join(f'<div><img src="{a}.jpg">'+(f'<p class="n"><b>{l}</b></p>' if l else '')+'</div>' for a,l in P)
    t=(f'<p class="n">'+' &nbsp;·&nbsp; '.join(f'<b>{n}×</b> {x}' for _,n,x in s['parts'])+'</p>' if s['parts'] else '')+f'<p>{s["t"]}</p><p class="k">☐ <b>Check:</b> {s["ok"]}</p>'
    return f'<div class="s"><h2>Step {i+1}: {s["h"]}</h2>{f}<div{" class=w" if len(P)>1 else ""}>{t}</div></div>'
if __name__=='__main__': # voice: python3 buildguide.py
    import re,os,subprocess,numpy as np,soundfile as sf
    from kokoro_onnx import Kokoro
    H=os.path.dirname(os.path.abspath(__file__)); T='/home/claude/work/tts/'; k=Kokoro(T+'kokoro-v1.0.onnx',T+'voices-v1.0.bin'); src=open(H+'/video/tts.py').read(); ns={'re':re}; exec(src[src.index("N='zero"):src.index('for name in')],ns)
    import sys; only=[int(x) for x in sys.argv[1:]]
    for i,s in enumerate(S):
        if only and i+1 not in only: continue
        t=re.sub('<[^>]+>','',f"Step {i+1}. {s['h']}. {s['t']} Check. {s['ok']}").replace('1 1/4','one and a quarter').replace('1/8-inch','one-eighth inch').replace('3/8-inch','three-eighths inch').replace('5/8 inch','five-eighths of an inch')
        o=[]
        for x in re.split(r'(?<=[.?!])\s+',t): a,r=k.create(ns['say'](x),voice='af_heart',speed=.95); o+=[a.astype('float32'),np.zeros(int(r*.22),'float32')]
        sf.write('/tmp/v.wav',np.concatenate(o),r); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/v.wav','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-ac','1','-b:a','64k',f'{H}/../docs/media/{G["file"]}/step-{i+1:02d}.mp3'],check=True)
