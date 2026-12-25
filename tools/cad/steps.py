"""Words for each 3D model. Our own wording; the full guides are in myPLTW."""
import json,os,glob
MD=os.path.dirname(os.path.abspath(__file__))+'/../../docs/models/'
GUIDE='Use the build guide for the exact holes.'
ASM={
'a1-1':dict(model='g1-1',credit='VEX EXP part models in the 3D view © VEX Robotics, used with permission. ',note='To build it, open the <a href="build-1-1.html">animated build guide</a>.',ui=dict(turn='Turn the crank',move='Move the crank to an end gear',moveb='Move the crank to the middle',dir=-1,done='<b>Crank on the middle gear.</b> Both end gears are outputs. They turn <b>opposite</b> to the crank.',end='<b>Crank on the end gear.</b> The middle gear is now an idler. The far gear turns the <b>same</b> way as the crank.'),steps=[
 ['Hold the shaft.','Bolt a bearing flat to the front of the plate with two long screws and two nuts. The top hole stays open for the shaft.'],
 ['Hold it from the back, too.','Bolt the standoff retainer to the back with the short screw. Now the shaft has two points of support.'],
 ['Add the big gear.','Slide the 3-inch shaft through. Then add the spacer, the 60-tooth gear, the shaft adapter, and the collars.'],
 ['Add the crank.','Push the hand crank onto the shaft. Lock it with a collar. Try a spin!'],
 ['Get ready for two more gears.','Bolt a bearing flat on each side of the big gear.'],
 ['Add the end gears.','On each side, add a 4-inch shaft, a spacer, a 48-tooth gear, an adapter, and collars. Make sure the teeth fit together.']]),
'a1-2':dict(note=GUIDE,ui=dict(turn='Run the motor',dir=-1,done='<b>The motor turns the middle gear.</b> That gear turns both end gears, and they spin the <b>opposite</b> way.'),steps=[
 ['Start with your 1.1 build.','Put the crank back on the middle gear if you moved it.'],
 ['Take off the crank.','Pull off the crank and its collar. On the back, take off the two nuts behind the middle gear. Leave the screws in.'],
 ['Add the motor.','Slide the big gear off the front. Push the motor onto the shaft from the back, and tighten the two screws into it. Then put the big gear back.']]),
'a1-3':dict(note=GUIDE,ui=dict(turn='Drive the wheels',dir=1,done='<b>One motor turns all four wheels.</b> The motor turns the middle gear. That gear turns both end gears, and each end gear turns a pair of wheels.'),steps=[
 ['Start with your 1.2 build.','You need the gear train with the motor on the back.'],
 ['Add the back wheels.','On each shaft, add a click-on spacer, a wheel with its adapter, and a collar.'],
 ['Add the front wheels.','Add a wheel, an adapter, and a collar on the front of each shaft. Spin the wheels by hand to check them.'],
 ['Add the gusset.','Bolt the 90-degree gusset to the end of the plate. It holds up the Brain.'],
 ['Add the Brain bracket.','Bolt the mounting bracket to the top of the gusset with two screws and two nuts.'],
 ['Attach the Brain.','Set the Brain in the bracket. Put in four short screws, two on each side.'],
 ['Slide in the battery.','Push it in until it clicks.'],
 ['Plug in the motor.','Run the Smart Cable from the motor to Smart Port 1. Keep it away from the wheels.']]),
'a1-4':dict(note=GUIDE,ui=dict(turn='Do the shuffle',dir=1,done='<b>Ready to dance.</b> Press the bumper, and the program starts. Your robot rolls one way, and then the other.'),steps=[
 ['Start with your Res-Q-Bot.','We turned the robot around so you can see the end where the bumper goes.'],
 ['Build the bumper part.','Bolt the bumper switch to a 90-degree gusset with two long screws and two nuts.'],
 ['Attach it to the robot.','Bolt the gusset to the end of the plate, with the retainer on the other side. The bumper faces out.'],
 ['Plug it in.','Run the cable up to 3-Wire Port A on the Brain. Keep it away from the wheels.']]),
'a1-7':dict(note='This is the double universal joint from the build guide. Your cat toy uses the same kind of joint, but you build that from the sketches.',ui=dict(turn='Turn the crank',dir=-1,done='<b>The motion goes around two bends.</b> You turn the crank on one side, and the cam turns on the other.'),steps=[
 ['Make the base.','Cross the two long plates. Bolt them together in the middle with a bearing flat.'],
 ['Add the first stand.','Put a bearing flat on each side of the angle gusset. Then bolt it to the plate.'],
 ['Add the second stand.','Build another one, and bolt it to the end of the other plate.'],
 ['Add the crank shaft.','Slide a 4-inch shaft through the first stand. Put a universal joint on the end.'],
 ['Add the middle shaft.','Join a second shaft to the first joint. Put the second universal joint on its other end.'],
 ['Add the last shaft.','Slide it through the second stand and into the joint. Add a collar.'],
 ['Add the cam.','Put on a collar, the drop-off cam, and another collar.'],
 ['Add the crank.','Put on a collar, the crank, and another collar. Turn it slowly.']]),
'a1-8':dict(note='This is the bevel gear part from the build guide. You design the rest of your tall device around it. '+GUIDE,ui=dict(turn='Turn the crank',dir=1,done='<b>The turn goes around a corner.</b> The big gear has 32 teeth, and the small gear has 16. So the tall shaft turns twice for each turn of the crank.'),steps=[
 ['Support the tall shaft.','Bolt one bearing flat above the bracket and one below it.'],
 ['Support the crank shaft.','Bolt a bearing flat inside each leg of the bracket.'],
 ['Add the tall shaft.','Slide a 12-inch shaft down through the top. Add the small bevel gear, with a collar above the bracket and one below the gear.'],
 ['Add the crank shaft.','Slide the other 12-inch shaft in from the side. Add the big bevel gear and its collars. The teeth should touch without squeezing.'],
 ['Add the crank.','Put a collar on each side of it.']]),
'a2-3':dict(note='This is one example of a finished decoration: a flower that grows when you walk up. Build the cam and follower with the <a href="build-2-3.html">build guide</a>. Then design your own decoration around it.',ui=dict(turn='Walk up to it',dir=1,done='<b>The flower grows when it sees you.</b> The sensor finds your hand, and the Brain starts the motor. The cam lifts the flower a little at a time. Then the flower drops back down.'),steps=[
 ['Make a wide base.','Cross two long plates. Bolt them together with four screws. A wide base can’t tip as easily.'],
 ['Stand up the tall plate.','Bolt the winch bracket behind it and a 90-degree gusset in front. Bolt the gusset to the base.'],
 ['Add side supports.','Bolt an angle gusset on each side. Push on the tower. It shouldn’t wobble.'],
 ['Add the motor.','Put the bearing flat in front and the motor in back. Two screws hold them both.'],
 ['Add the cam.','Slide the shaft into the motor. Add a spacer, the cam, and a collar.'],
 ['Add the guide.','Bolt the follower bracket above the cam, with a spacer behind each corner. It keeps the follower straight.'],
 ['Drop in the follower.','Slide it down through the bracket until its wheel rests on the cam. Turn the cam by hand to test it.'],
 ['Put the Brain down low.','Bolt the bracket to the back of the base. Add the Brain and the battery. Their weight helps hold the tower up.'],
 ['Add the sensor.','Bolt the optical sensor to a gusset, facing the person. Plug the motor into Port 1 and the sensor into Port 2. Keep both cables away from the cam.'],
 ['Decorate it last.','This one is a cardstock flower with grass. Keep yours light, and test it again after you add it.']]),
'a2-4':dict(note='This is one example of an assembly line. In 2.4, your team designs its own, so yours can look different.',ui=dict(turn='Turn the crank',dir=1,done='<b>Cubes go from START to FINISH.</b> The crank turns one sprocket, and the chain turns the other one the same way. The tall green links push the cubes along.'),steps=[
 ['Build the back of the frame.','Bolt two bars to the long plate for legs. Bolt each leg to a foot plate with a 90-degree gusset.'],
 ['Add the sprockets.','On each end, add a bearing flat, a shaft, a sprocket, and collars. Look from above, and line up the two sprockets.'],
 ['Add the chain.','Snap the links together around both sprockets. Put in a tall tank tread link after every 15 chain links. These push the cubes.'],
 ['Build the front of the frame.','Add two more legs and two long bars. The low bar holds the shafts. The high bar is a rail, so cubes can’t fall off.'],
 ['Add the crank.','Lock it on with a collar. Turn it slowly. The chain should go all the way around without catching.'],
 ['Add a ramp and signs.','Make a cardboard ramp for the finish. Leave a gap so the tall links don’t hit it.'],
 ['Load the cubes.','Set each cube on the chain in front of a tall link. Take it out when it gets to the finish.']])}
def asm(g):
    a=ASM.get(g)
    if not a: return ''
    f=glob.glob(MD+g+'-*.step')[0]; mb=max(1,round(os.path.getsize(f)/1e6)); u=a['ui']; q=lambda x:json.dumps(x,ensure_ascii=False)
    b=lambda k,t,c='':f'<button class="sim__btn{c}" type="button" data-asm="{k}">{t}</button>'
    import buildguide; G=next((x for x in buildguide.GUIDES if x['slug']==g and g!='a1-1'),None)
    ex=g=='a2-3' # 2.3 also keeps its finished example
    if G: card=f'''<h2 id="{"guide" if ex else "model"}">Build it step by step</h2><div class="gcard"><a href="{G["file"]}.html"><img src="media/{G["file"]}/step-{len(G["S"]):02d}.jpg" alt="The finished {G["title"]} build in 3D" width="900" height="620" loading="lazy"></a><div><p><strong>{G["h1"]}</strong></p><p>The build guide shows you every step. Watch the parts go on, turn the model with your finger, and check your work as you go.</p><p><a class="gcard__go" href="{G["file"]}.html">▶ Open the build guide</a></p><p><a href="media/{G["file"]}/{G["file"]}.pdf" target="_blank" rel="noopener">🖨 Print it (PDF)</a></p></div></div>'''+(f'<p class="sources">{buildguide.credit(G)}</p>' if ex else '')
    if G and not ex: return card+f'''<div class="card card--cad"><p class="card__title">📐 Open it in Onshape</p><p><a href="models/{os.path.basename(f)}" download>Download the CAD file</a> (STEP, {mb} MB). In Onshape, choose <b>Create</b>, then <b>Import</b>, and pick the file. The parts in this file are simple models close to VEX sizes. They are not official VEX parts.</p></div><p class="sources">{buildguide.credit(G)}</p>'''
    return (card if ex else '')+f'''<h2 id="model">{"See an example in 3D" if ex else "See the build in 3D"}</h2><p>Drag to turn it. Pinch to zoom. Step through the build, or slide the parts apart to see how they fit. {a["note"]}</p>
<div class="sim asm" data-model="models/{a.get("model",g)}.json" data-ui="{q(u).replace("&","&amp;").replace(chr(34),"&quot;")}"><script type="application/json">{q(a["steps"])}</script><div class="asm__view"></div>
<div class="asm__row"><strong data-asm="step" class="asm__n">Loading…</strong><span data-asm="part" class="asm__p">Tap a part to see its name.</span></div><p class="sim__say asm__say" aria-live="polite">The 3D model loads when you get here.</p>
<div class="sim__bar">{b("prev","← Back")}{b("next","Next step →"," sim__btn--go")}{b("first","Start at step 1")}{b("home","Reset the view")}</div>
<div class="sim__ctl"><label>Pull it apart <input type="range" min="0" max="100" value="0" data-asm="ex"></label></div>
<div class="sim__bar">{b("turn",u["turn"])}{b("move",u["move"]) if "move" in u else ""}</div></div>
<details class="transcript"><summary>Read the steps</summary><ol>'''+''.join(f'<li><strong>{x}</strong> {y}</li>' for x,y in a['steps'])+f'''</ol></details>
<div class="card card--cad"><p class="card__title">📐 Open it in Onshape</p><p><a href="models/{os.path.basename(f)}" download>Download the CAD file</a> (STEP, {mb} MB). In Onshape, choose <b>Create</b>, then <b>Import</b>, and pick the file. The parts in this file are simple models close to VEX sizes. They are not official VEX parts.</p></div>'''+(f'<p class="sources">{a["credit"]}</p>' if 'credit' in a else '')
