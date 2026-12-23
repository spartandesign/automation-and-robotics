"""Full-length page parts for activities that have videos, a screencast, live animations and research."""
import json,os
H=os.path.dirname(__file__)
def video(name,label,cap):
    j=json.load(open(f'{H}/video/{name}.json')); s=round(j['total']); tr=' '.join(x['cap'] for x in j['segs'])
    return f'''<figure class="video"><video controls preload="metadata" playsinline poster="media/{name}-poster.jpg" aria-label="{label}"><source src="media/{name}.mp4" type="video/mp4">Your browser can’t play this video. <a href="media/{name}.mp4">Download it here</a>.</video><figcaption>{cap} ({s//60}:{s%60:02}). Captions are built in.</figcaption></figure><details class="qa"><summary>Read the words instead</summary><p>{tr}</p></details>'''
card=lambda k,t,b:f'<div class="card card--{k}"><p class="card__title">{t}</p>{b}</div>'
def step(n,t,goal,items,chk='',fix=''):
    return f'<div class="tut__step"><h3>Step {n}: {t}</h3><p class="tut__goal"><b>Goal:</b> {goal}</p><ol>'+''.join(f'<li>{x}</li>' for x in items)+'</ol>'+(f'<p class="tut__check"><b>Check:</b> {chk}</p>' if chk else '')+(f'<p class="tut__fix"><b>If not:</b> {fix}</p>' if fix else '')+'</div>'
a=lambda u,t:f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
KB='https://kb.vex.com/hc/en-us/articles/'
GEARLIVE='''<div class="sim"><canvas class="live" id="gt" width="760" height="330" role="img" aria-label="A motor turning a row of three gears"></canvas><div class="sim__bar"><button class="sim__btn sim__btn--go" id="gtgo" type="button">Start the motor</button><button class="sim__btn" id="gtrev" type="button">Reverse</button><button class="sim__btn" id="gtslow" type="button" aria-pressed="false">Slow motion</button></div><p class="sim__say" id="gtsay" aria-live="polite">Press Start. Watch which gears turn the same way.</p></div>'''
SORT='''<div class="sim" id="io"><p class="sim__say">Input or output? Pick one for each part.</p><div class="io">'''+''.join(f'<div class="io__r" data-a="{k}"><span>{t}</span><button class="sim__btn" type="button" data-v="in">Input</button><button class="sim__btn" type="button" data-v="out">Output</button></div>' for t,k in [('Bumper switch','in'),('Smart Motor','out'),('Optical sensor','in'),('LED light','out'),('Brain screen showing words','out')])+'''</div><p class="sim__legend" id="iosay" aria-live="polite">0 of 5 correct</p></div>'''
WAITSIM='''<div class="sim"><canvas class="live" id="wt" width="760" height="380" role="img" aria-label="Program blocks beside a motor and gears"></canvas><div class="sim__bar"><label>Wait block: <select id="wts"><option value="0">none</option><option value="1">1 second</option><option value="3" selected>3 seconds</option><option value="10">10 seconds</option></select></label><button class="sim__btn sim__btn--go" id="wtgo" type="button">Run the program</button></div><p class="sim__say" id="wtsay" aria-live="polite">Pick a wait time. Predict, then press Run.</p></div>'''
P12=dict(
 extra=['watch','code','fix','recap','research','check'],
 body=lambda S:f'''
<h2 id="watch">Watch first</h2>
{video('a1-2-walkthrough','Narrated introduction to On the Move, with captions','Introduction and recap')}
<section id="system"><h2>Input, process, output</h2>{S['system']}<h3>Try it: sort the parts</h3>{SORT}</section>
<h2 id="mech">See it move</h2><p>In 1.1, your hand was the input. Now a motor turns the driving gear.</p>{GEARLIVE}
<p>Gears that touch turn opposite ways. With three gears, the first and last turn the <b>same</b> way.</p>
<section id="ports"><h2>Ports and device names</h2>{S['ports']}</section>
<section id="wait"><h2>Why the wait block matters</h2>{S['wait']}<h3>Try it: change the wait</h3>{WAITSIM}</section>
<h2 id="code">Programming screencast</h2>
<p>Watch it once. Then play it again and pause after each step while you do it in VEXcode EXP.</p>
{video('a1-2-screencast','Narrated programming screencast for On the Move, with captions','Programming, step by step')}
{card('note','About this screencast','<p>The screen is re-created for teaching. It is not a recording of the real app, so your buttons may look a little different.</p>')}
<h3>The same steps in writing</h3><div class="tut">
{step(1,'Save and connect','Your Brain is connected and your project has a name.',['Plug the motor into <b>Smart Port 1</b>.','Turn on the Brain and connect it to your computer.','Name the project <b>A12_RunMotor</b>, plus your initials.'],'VEXcode shows the Brain is connected.','Try unplugging the USB cable and plugging it back in.')}
{step(2,'Add the motor','VEXcode knows which port the motor is on.',['Open <b>Devices</b> and choose <b>Add a device</b>.','Pick <b>Motor</b>, then <b>Port 1</b>.','Change the name to <b>FirstMotor</b>. Choose <b>Done</b>.'],'FirstMotor shows up in the Motion blocks.','Open Devices again and look for your motor in the list.')}
{step(3,'Spin and stop','See what happens with no wait.',['Drag a <b>spin</b> block under <b>when started</b>.','Drag a <b>stop</b> block under it, and pick FirstMotor.','Predict what will happen. Then Download and Run.'],'The motor barely moves, or doesn’t seem to move at all. That is supposed to happen.')}
{step(4,'Add the wait','The gears turn for 10 seconds.',['Open the <b>Logic</b> drawer.','Drag a <b>wait</b> block between spin and stop.','Change the number to <b>10</b>.','Download again, then Run.'],'The gears turn for 10 seconds and stop.','Use the list below.')}
</div>
<h2 id="fix">If the motor doesn’t move</h2><ol><li>Does the port in VEXcode match the port on the Brain?</li><li>Is the Brain on, with a charged battery?</li><li>Did you download your newest version?</li><li>Do the gears turn freely by hand when the program is off?</li></ol><p>Check one thing at a time, then test again.</p>
<h2 id="recap">Recap</h2><ul><li>An automated system has an <b>input</b>, a <b>process</b>, and an <b>output</b>.</li><li>The port in your code has to match the port on the Brain.</li><li>A clear name, like FirstMotor, makes code easier to read.</li><li>A wait block gives the motor time to work before the next block runs.</li></ul>
<h2 id="research">Research: motors on the move</h2>
<h3>On Mars</h3><p>NASA’s Perseverance rover has six wheels, and each wheel has its own motor. It can also plan a path around rocks without waiting for a driver on Earth. Input, process, output, just like your build.</p>
<h3>At home</h3><p>A robot vacuum uses sensors to notice walls and stairs. Its brain decides what to do, and motors turn the wheels and brushes.</p>
{card('tip','Look it up',f"<ol><li>Read {a('https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/','NASA’s page on the rover’s parts')}. Find one input and one output.</li><li>Read {a('https://electronics.howstuffworks.com/gadgets/home/robotic-vacuum.htm','how robotic vacuums work')}. What does the vacuum do when it senses a stair?</li><li>Who is helped by a machine like this? Who might be hurt by it? Use what you find in your Evidence Doc reflection.</li></ol>")}
<h2 id="check">Check your understanding</h2>
<details class="qa"><summary>Your motor is plugged into Port 4, but VEXcode says Port 1. What happens?</summary><p>The motor won’t move. The Brain sends the command to Port 1. Move the cable, or change the port in Devices.</p></details>
<details class="qa"><summary>Is a motor an input or an output? How do you know?</summary><p>An output. It makes something happen after the Brain decides.</p></details>
<details class="qa"><summary>You changed the wait from 10 to 5, but it still spins for 10 seconds. Why?</summary><p>The Brain still has the old program. Download the new version, then run it.</p></details>
<h2>Key terms</h2><div class="terms">{''.join(f'<span class="term">{t}</span>' for t in ['automation','system','input','process','output','Brain','Smart Port','motor','driving gear','driven gear','idler gear','wait block'])}</div>
<p class="sources"><strong>Sources:</strong> VEX Library: {a(KB+'4415771380372-Configuring-Smart-Motors-in-VEXcode-EXP','Configuring Smart Motors')}, {a(KB+'4415771397652-Understanding-Waiting-and-Non-Waiting-Blocks-in-VEXcode-EXP','Waiting and Non-Waiting Blocks')}. NASA: {a('https://science.nasa.gov/mission/mars-2020-perseverance/rover-components/','Rover Components')}, {a('https://www.nasa.gov/solar-system/nasas-self-driving-perseverance-mars-rover-takes-the-wheel/','Self-Driving Perseverance')}. HowStuffWorks: {a('https://electronics.howstuffworks.com/gadgets/home/robotic-vacuum.htm','How Robotic Vacuums Work')}. The activity itself is in myPLTW.</p>''')
FULL={'a1-2':P12}
