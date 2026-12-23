"""Words for each 3D model. Our own wording; the full guides are in myPLTW."""
import json,os,glob
MD=os.path.dirname(os.path.abspath(__file__))+'/../../docs/models/'
GUIDE='Use the build guide in myPLTW for the exact holes.'
ASM={
'a1-1':dict(note=GUIDE,ui=dict(turn='Turn the crank',move='Move the crank to an end gear',moveb='Move the crank to the middle',dir=-1,done='<b>Crank on the middle gear.</b> Both end gears are outputs. They turn <b>opposite</b> to the crank.',end='<b>Crank on the end gear.</b> The middle gear is now an idler. The far gear turns the <b>same</b> way as the crank.'),steps=[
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
'a1-7':dict(note='This is the double universal joint from the myPLTW guide. Your cat toy uses the same kind of joint, but you build that from the sketches.',ui=dict(turn='Turn the crank',dir=-1,done='<b>The motion goes around two bends.</b> You turn the crank on one side, and the cam turns on the other.'),steps=[
 ['Make the base.','Cross the two long plates. Bolt them together in the middle with a bearing flat.'],
 ['Add the first stand.','Put a bearing flat on each side of the angle gusset. Then bolt it to the plate.'],
 ['Add the second stand.','Build another one, and bolt it to the end of the other plate.'],
 ['Add the crank shaft.','Slide a 4-inch shaft through the first stand. Put a universal joint on the end.'],
 ['Add the middle shaft.','Join a second shaft to the first joint. Put the second universal joint on its other end.'],
 ['Add the last shaft.','Slide it through the second stand and into the joint. Add a collar.'],
 ['Add the cam.','Put on a collar, the drop-off cam, and another collar.'],
 ['Add the crank.','Put on a collar, the crank, and another collar. Turn it slowly.']]),
'a1-8':dict(note='This is the bevel gear part from the myPLTW guide. You design the rest of your tall device around it. '+GUIDE,ui=dict(turn='Turn the crank',dir=1,done='<b>The turn goes around a corner.</b> The big gear has 32 teeth, and the small gear has 16. So the tall shaft turns twice for each turn of the crank.'),steps=[
 ['Support the tall shaft.','Bolt one bearing flat above the bracket and one below it.'],
 ['Support the crank shaft.','Bolt a bearing flat inside each leg of the bracket.'],
 ['Add the tall shaft.','Slide a 12-inch shaft down through the top. Add the small bevel gear, with a collar above the bracket and one below the gear.'],
 ['Add the crank shaft.','Slide the other 12-inch shaft in from the side. Add the big bevel gear and its collars. The teeth should touch without squeezing.'],
 ['Add the crank.','Put a collar on each side of it.']]),
'a2-3':dict(note='This is an example we made with the parts from the 2.3 list. Your guide in myPLTW may look different, so use it for the exact build.',ui=dict(turn='Run the motor',dir=1,done='<b>Spinning turns into up and down.</b> The cam pushes the follower up a little at a time. Then the follower drops all at once.'),steps=[
 ['Make a wide base.','Bolt the tall plate to a bracket and a wide base plate, so it can’t tip over.'],
 ['Add the motor.','Put the motor behind the plate. The bearing flat goes in front.'],
 ['Add the cam.','Slide the shaft into the motor. Add a spacer, the cam, and a collar.'],
 ['Add the guide.','Bolt the follower bracket above the cam. It keeps the follower straight.'],
 ['Drop in the follower.','Slide it down through the bracket until its wheel rests on the cam.'],
 ['Decorate it.','Add something light to the top. Test it again after you do.']]),
'a2-4':dict(note='This is one example. In 2.4, your team designs its own, so yours can look different.',ui=dict(turn='Turn the crank',dir=1,done='<b>One turn moves the whole chain.</b> Both sprockets turn the same way, and the cube rides along the top.'),steps=[
 ['Make the frame.','Bolt a bracket under each end of the long plate, so it stands up.'],
 ['Add the sprockets.','On each end, add bearing flats, a shaft, a sprocket, and collars. Look from above, and line them up.'],
 ['Add the chain.','Snap the links together around both sprockets. Take out a link if it sags too much.'],
 ['Add the crank.','Put a collar on each side of it.'],
 ['Move a cube.','Add a pusher to the chain, and set the cube in front of it.']])}
def asm(g):
    a=ASM.get(g)
    if not a: return ''
    f=glob.glob(MD+g+'-*.step')[0]; mb=max(1,round(os.path.getsize(f)/1e6)); u=a['ui']; q=lambda x:json.dumps(x,ensure_ascii=False)
    b=lambda k,t,c='':f'<button class="sim__btn{c}" type="button" data-asm="{k}">{t}</button>'
    return f'''<h2 id="model">See the build in 3D</h2><p>Drag to turn it. Pinch to zoom. Step through the build, or slide the parts apart to see how they fit. {a["note"]}</p>
<div class="sim asm" data-model="models/{g}.json" data-ui="{q(u).replace("&","&amp;").replace(chr(34),"&quot;")}"><script type="application/json">{q(a["steps"])}</script><div class="asm__view"></div>
<div class="asm__row"><strong data-asm="step" class="asm__n">Loading…</strong><span data-asm="part" class="asm__p">Tap a part to see its name.</span></div><p class="sim__say asm__say" aria-live="polite">The 3D model loads when you get here.</p>
<div class="sim__bar">{b("prev","← Back")}{b("next","Next step →"," sim__btn--go")}{b("first","Start at step 1")}{b("home","Reset the view")}</div>
<div class="sim__ctl"><label>Pull it apart <input type="range" min="0" max="100" value="0" data-asm="ex"></label></div>
<div class="sim__bar">{b("turn",u["turn"])}{b("move",u["move"]) if "move" in u else ""}</div></div>
<details class="transcript"><summary>Read the steps</summary><ol>'''+''.join(f'<li><strong>{x}</strong> {y}</li>' for x,y in a['steps'])+f'''</ol></details>
<div class="card card--cad"><p class="card__title">📐 Open it in Onshape</p><p><a href="models/{os.path.basename(f)}" download>Download the CAD file</a> (STEP, {mb} MB). In Onshape, choose <b>Create</b>, then <b>Import</b>, and pick the file. The parts are simple models close to VEX sizes. They are not official VEX parts.</p></div>'''
