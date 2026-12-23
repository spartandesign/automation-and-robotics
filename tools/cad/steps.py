"""Words for each 3D model. Our own wording; the full guide is in myPLTW."""
import json
ASM={'a1-1':dict(model='models/a1-1.json',step='models/a1-1-gear-train.step',steps=[
 ['Hold the shaft.','Bolt a bearing flat to the front of the plate with two long screws and two nuts. The top hole stays open for the shaft.'],
 ['Hold it from the back, too.','Bolt the standoff retainer to the back with the short screw. Now the shaft has two points of support.'],
 ['Add the big gear.','Slide the 3-inch shaft through. Then add the spacer, the 60-tooth gear, the shaft adapter, and the collars.'],
 ['Add the crank.','Push the hand crank onto the shaft. Lock it with a collar. Try a spin!'],
 ['Get ready for two more gears.','Bolt a bearing flat on each side of the big gear.'],
 ['Add the end gears.','On each side, add a 4-inch shaft, a spacer, a 48-tooth gear, an adapter, and collars. Make sure the teeth fit together.']])}
def asm(g):
    a=ASM.get(g)
    if not a: return ''
    b=lambda k,t,c='':f'<button class="sim__btn{c}" type="button" data-asm="{k}">{t}</button>'
    return f'''<h2 id="model">See the build in 3D</h2><p>Drag to turn it. Pinch to zoom. Step through the build, or slide the parts apart to see how they fit. Use the build guide in myPLTW for the exact holes.</p>
<div class="sim asm" data-model="{a["model"]}"><script type="application/json">{json.dumps(a["steps"],ensure_ascii=False)}</script><div class="asm__view"></div>
<div class="asm__row"><strong data-asm="step" class="asm__n">Loading…</strong><span data-asm="part" class="asm__p">Tap a part to see its name.</span></div><p class="sim__say asm__say" aria-live="polite">The 3D model loads when you get here.</p>
<div class="sim__bar">{b("prev","← Back")}{b("next","Next step →"," sim__btn--go")}{b("first","Start at step 1")}{b("home","Reset the view")}</div>
<div class="sim__ctl"><label>Pull it apart <input type="range" min="0" max="100" value="0" data-asm="ex"></label></div>
<div class="sim__bar">{b("turn","Turn the crank")}{b("move","Move the crank to an end gear")}</div></div>
<details class="transcript"><summary>Read the steps</summary><ol>'''+''.join(f'<li><strong>{x}</strong> {y}</li>' for x,y in a['steps'])+f'''</ol></details>
<div class="card card--cad"><p class="card__title">📐 Open it in Onshape</p><p><a href="{a["step"]}" download>Download the CAD file</a> (STEP, 5 MB). In Onshape, choose <b>Create</b>, then <b>Import</b>, and pick the file. The parts are simple models close to VEX sizes. They are not official VEX parts.</p></div>'''
