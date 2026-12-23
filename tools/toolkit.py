"""Plan and Debug page: flowcharts, port maps, comments, tracing charts, and blank templates (docs/media/templates)."""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); D=H+'/../docs/'
sys.path.insert(0,H+'/video')
from figs import *
from vexmap import MAP
from PIL import Image
ul=lambda *x:'<ul>'+''.join(f'<li>{y}</li>' for y in x)+'</ul>'
ol=lambda *x:'<ol>'+''.join(f'<li>{y}</li>' for y in x)+'</ol>'
tb=lambda *r:'<div class="tablewrap"><table class="dtable"><tbody>'+''.join('<tr>'+''.join(f'<{"th" if k==0 else "td"}>{c}</{"th" if k==0 else "td"}>' for c in x)+'</tr>' for k,x in enumerate(r))+'</tbody></table></div>'
def prog(code,name):
    p=MAP['P'][code]; o=D+f'media/starter/{name}.webp'
    im=Image.open(H+f'/video/vex/{p["n"]}.png').convert('RGBA'); bg=Image.new('RGBA',im.size,'white'); bg.alpha_composite(im); bg.convert('RGB').resize((im.width*2,im.height*2),Image.LANCZOS).save(o,quality=88,method=6); return p
def img(f,alt,w): i=Image.open(D+f); return f'<img class="tut__pic" src="{f}" width="{i.width}" height="{i.height}" style="max-width:{w}px" loading="lazy" alt="{alt}">'
def tracer(code,name,alt,rows,start,end):
    p=prog(code,name); R=[(a,b,c,p['b'][k]) for a,b,c,k in rows]
    return f'<div class="sim tracer"><script type="application/json">{json.dumps(dict(w=p["w"],h=p["h"],rows=R,start=start,end=end),ensure_ascii=False)}</script><div class="trace"><div class="trace__pic"><img src="media/starter/{name}.webp" width="{round(p["w"]*1.15)}" height="{round(p["h"]*1.15)}" alt="{alt}"><span class="trace__ring" hidden></span></div><div class="tablewrap"><table class="dtable"><thead><tr><th>Block</th><th>What it does</th><th>Is that what we want?</th></tr></thead><tbody></tbody></table></div></div><p class="sim__say" aria-live="polite"></p><div class="sim__bar"><button class="sim__btn" type="button" data-t="back">← Back</button><button class="sim__btn sim__btn--go" type="button" data-t="next">Trace the next block →</button><button class="sim__btn" type="button" data-t="again">Start over</button></div></div>'
fig=lambda x:f'<figure class="pic">{x}</figure>'
def body(card):
    T_='media/templates/'
    tpl=lambda f,t:f'<figure><a href="{T_}{f}.png"><img src="{T_}{f}.png" width="1600" height="1200" loading="lazy" alt="{t}, blank"></a><figcaption>{t}</figcaption></figure>'
    ok=tracer('0S;0w:3;0p:F:f;0w:4;0x:F','trace1','When started, wait 3 seconds, spin FirstMotor forward, wait 4 seconds, stop FirstMotor',
      [('when started','The program starts at 0 seconds.','Yes',0),('wait 3 seconds','Nothing moves yet. You have time to step back.','Yes',1),('spin forward','The wheels start to turn at 3 seconds.','Yes',2),('wait 4 seconds','The motor <b>keeps</b> turning while the program waits.','Yes',3),('stop','The robot stops at 7 seconds.','Yes',4)],
      'This robot should wait, drive, and stop. Does it? Trace it to find out.','<b>It works.</b> It drives from 3 seconds to 7 seconds, so it drives for 4 seconds.')
    bug=tracer('0S;0r;1i:o;2l:on;2q:M:f','trace2','When started, forever: if Optical2 found an object then set LEDA on and spin Motor1 forward for 90 degrees',
      [('when started','The program starts.','Yes',0),('forever','Everything inside will happen again and again.','Yes',1),('if found an object','A hand is there, so the answer is <b>yes</b>.','Yes',2),('set LEDA on','The light turns on.','Yes',3),('spin for 90 degrees','The door opens.','Yes',4),('if found an object','The hand is gone, so the answer is <b>no</b>. It skips the blocks inside.','No. Look here.',2)],
      'The light should go off when the hand goes away. It stays on. Trace the program to find out why.','<b>Found it.</b> When the answer is no, nothing tells the light to turn off. Use <b>if-then-else</b>, and put “set LEDA off” in the else part.')
    return ('<div class="lede"><p><strong>Four tools for every project.</strong> Two help you plan before you code. Two help you find what went wrong.</p></div><article class="prose wrap">'
    '<section id="which"><h2>Which tool do I need?</h2>'+tb(['When','Use this','You learn it in'],['Before you code','<a href="#flowchart">Flowchart</a>','<a href="a1-4.html#flowchart">1.4 Robot Shuffle</a>'],['Before you plug things in','<a href="#portmap">Port map</a>','<a href="a1-2.html">1.2 On the Move</a>'],['While you code','<a href="#comments">Comments</a>','<a href="a1-3.html">1.3 Rescue Mission</a>'],['When it doesn’t work, or on a test','<a href="#tracing">Tracing chart</a>','<a href="a1-3.html">1.3 Rescue Mission</a>'])+'</section>'
    '<section id="flowchart"><h2>Flowcharts</h2><p>A flowchart shows your plan as a picture. Each shape has a job.</p>'+tb(['Shape','What goes in it'],['Oval','Start or end'],['Rectangle','One action'],['Diamond','A yes-or-no question'],['Arrow','What happens next'])
    +'<h3>From flowchart to code</h3><p>Here is a plan and the program that matches it. Find the diamond. Then find the <b>if</b> block.</p>'+fig(flow([('o','Start'),('d','Is someone|near?','Turn it off.|Check again.'),('r','Turn the LED on'),('r','Go back and check again')],'Flowchart: Start. Is someone near? No: turn it off and check again. Yes: turn the LED on. Then go back and check again.'))+img('media/starter/light.webp','When started, forever: if Optical2 found an object, set LEDA on. Else, set LEDA off',380)
    +'<p>The arrow that goes back to check again is the <b>forever</b> loop.</p><h3>Check your flowchart</h3>'+ul('It has a start.','Each rectangle has only one action.','Every diamond has a <b>yes</b> arrow and a <b>no</b> arrow.','A partner can follow it with a finger, without your help.')+'</section>'
    '<section id="portmap"><h2>Port maps</h2><p>A port map lists where each cable goes. Make it <strong>before</strong> you plug anything in. Then use it to add your devices in VEXcode.</p>'+fig(brain())
    +tb(['Device','Name in VEXcode','Port','Input or output?'],['Smart Motor','GateMotor','1','Output'],['Optical sensor','Optical2','2','Input'],['LED','LEDA','A','Output'],['Bumper switch','StartButton','B','Input'])
    +'<h3>Check your port map</h3>'+ul('No two devices share a port.','Motors and the optical sensor use a <b>number</b>.','Bumper switches and LEDs use a <b>letter</b>.','The names and ports match your Devices list in VEXcode.')+'</section>'
    '<section id="comments"><h2>Comments</h2><p>A comment is a note for people. The Brain skips it. Drag one from the bottom of the <b>Logic</b> drawer, and then type.</p>'+tb(['Doesn’t help much','Helps your partner'],['wait','Time to step back before it drives'],['spin','Open the gate far enough for one cube'],['if','Did someone walk up?'])
    +'<p>Put one at the top to say what the program is for. Add another anywhere a teammate might get confused.</p></section>'
    '<section id="tracing"><h2>Tracing charts</h2><p>To <strong>trace</strong> a program, you act like the Brain. Read one block at a time, and write what really happens. Use it to find a bug, or to read a program on a test.</p>'
    '<h3>Try it: trace a program that works</h3>'+ok+'<h3>Try it: trace a program with a bug</h3>'+bug
    +'<h3>Tracing tips</h3>'+ul('Write what the block <strong>does</strong>, not what you hoped it would do.','Keep track of the time after every wait.','For a loop, trace it twice. The second time can be different.','For an <b>if</b> block, trace it once for yes and once for no.','Stop at the first “No.” Fix that part, and test again.')+'</section>'
    '<section id="templates"><h2>Blank templates</h2>'+ol('Tap a picture to open it.','Press and hold it, and then tap <b>Save to Photos</b>.','In <b>Photos</b>, tap <b>Edit</b>, and then the <b>Markup</b> pen.','Draw and label. Tap <b>Done</b>.','In your Doc, tap the box. Tap <b>+</b>, <b>Image</b>, and <b>From Photos</b>.')
    +'<p>You can also draw on paper and take a photo.</p><div class="tpl">'+tpl('flowchart','Flowchart')+tpl('tracing','Tracing chart')+tpl('portmap','Port map')+'</div></section></article>')
