/* door.js: 2.1 wiring steps, word cards, and "be the Brain" practice. Nothing is saved or sent. */
(function () {
  let au; document.querySelectorAll("[data-word]").forEach(b => b.addEventListener("click", () => { if (au) au.pause(); au = new Audio(b.dataset.word); au.play(); }));
  const still = matchMedia("(prefers-reduced-motion:reduce)").matches;
  // ---------- wiring, one part at a time ----------
  const w = document.getElementById("wire");
  if (w && window.M) {
    const cx = w.querySelector("canvas").getContext("2d"), li = [...w.querySelectorAll("li")]; let n = 0, raf = 0, all = false;
    const draw = p => { cx.clearRect(0, 0, 760, 310); M.S.wire(cx, 0, { n, p }); };
    const go = k => { n = Math.max(0, Math.min(4, k)); li.forEach((x, i) => { x.hidden = !all && i !== n; x.classList.toggle("is-on", all && i === n); }); w.querySelector("[data-w='-1']").disabled = n === 0; w.querySelector("[data-w='1']").disabled = n === 4; cancelAnimationFrame(raf); if (still) return draw(1); let t0; const f = t => { t0 = t0 || t; const u = Math.min(1, (t - t0) / 1300); draw(u); if (u < 1) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
    w.querySelectorAll("[data-w]").forEach(b => b.onclick = () => { if (b.dataset.w === "0") { all = !all; b.textContent = all ? "One step at a time" : "See all the steps"; go(n); } else go(n + +b.dataset.w); });
    li.forEach((x, i) => x.value = i + 1); go(0);
  }
  // ---------- practice ----------
  const box = document.getElementById("practice-tool"); if (!box || !window.M) return;
  const v = x => ({ v: x }), IF = i => ({ k: "lo", c: 1, i, p: ["if", { h: "Optical2 found an object?" }, "then"] }), LED = (s, i) => ({ k: "wi", i, p: ["set", v("LEDA"), v(s)] }), SPIN = (d, i) => ({ k: "mo", i, p: ["spin", v("Motor1"), v(d), "for", { n: "90" }, "degrees"] }), WAIT = i => ({ k: "lo", i, p: ["wait", { n: "3" }, "seconds"] }), START = { k: "ev", p: ["when started"] }, EVER = { k: "lo", c: 1, p: ["forever"] }, ELSE = i => ({ k: "lo", e: 1, i, p: ["else"] });
  const prog = (L, E, o = {}) => { const i = L ? 1 : 0, a = [START]; if (L) a.push(EVER); a.push(IF(i), LED("on", i + 1), SPIN("forward", i + 1)); if (!o.nowait) a.push(WAIT(i + 1)); if (!o.noclose) a.push(SPIN(o.again ? "forward" : "reverse", i + 1)); if (E) a.push(ELSE(i), LED("off", i + 1)); return a; };
  const yn = [["yes", "Yes"], ["no", "No"]];
  const shuf = a => a.map(x => [Math.random(), x]).sort((p, q) => p[0] - q[0]).map(x => x[1]);
  const TR = []; [0, 1].forEach(E => [0, 1].forEach(P => { TR.push({ L: 0, E, P, on: 0 }); [0, 1].forEach(on => TR.push({ L: 1, E, P, on })); }));
  const BUG = [
    { p: prog(0, 1), s: "You run the program. Then you put your hand in front of the sensor, and nothing happens.", o: [["Put the if block inside a forever loop", 1], ["Add a longer wait", 0, "The program ends before it gets to the wait. What would make it check again?"], ["Turn the LED on sooner", 0, "The light isn’t the problem. How many times does this program check the sensor?"]], h: ["How many times does this program ask the question?", "The program has to keep asking."] },
    { p: prog(1, 0), s: "Everyone has left, but the light is still on.", o: [["Add an else part that sets LEDA off", 1], ["Take out the forever loop", 0, "Then it would check only one time. Which block tells the light to turn off?"], ["Move the LED to Port B", 0, "The light does turn on, so its port is right."]], h: ["Look for a block that turns the light off.", "What should happen when the answer is no?"] },
    { p: prog(1, 1, { nowait: 1 }), s: "The door opens and closes right away. No one has time to walk through.", o: [["Add a wait between the two spin blocks", 1], ["Take out the second spin block", 0, "Then the door would never close."], ["Spin for 180 degrees", 0, "That makes the door go farther. It doesn’t make it stay open."]], h: ["What happens between opening and closing?", "The Brain goes to the next block with no pause."] },
    { p: prog(1, 1, { noclose: 1 }), s: "The door opens, but it never closes.", o: [["Add a spin block set to reverse after the wait", 1], ["Make the wait shorter", 0, "The wait is fine. Which block closes the door?"], ["Set the LED off", 0, "That changes the light, not the door."]], h: ["Which block opens the door? Is there one that closes it?", "Reverse turns the motor back."] },
    { p: prog(1, 1, { again: 1 }), s: "After the wait, the motor turns farther open. It should close.", o: [["Change the second spin block to reverse", 1], ["Change the first spin block to reverse", 0, "The first one opens the door, and that part works."], ["Add another wait", 0, "The timing is fine. Look at which way each spin block turns."]], h: ["Read the two spin blocks. Are they the same?", "Forward opens. What closes?"] },
    { p: [START, EVER, SPIN("forward", 1), WAIT(1), SPIN("reverse", 1), IF(1), LED("on", 2), ELSE(1), LED("off", 2)], s: "The door opens and closes over and over, even when no one is there.", o: [["Move the spin blocks inside the if", 1], ["Take out the forever loop", 0, "Then the door would open one time, even with no one there."], ["Unplug the sensor", 0, "The sensor isn’t the problem. Do the spin blocks wait for a yes?"]], h: ["Which blocks are inside the if?", "Blocks outside the if run every time."] },
    { p: prog(1, 1), s: "The program looks right, and the light works. The motor never moves. Its cable is in Port 3.", o: [["Make the ports match: move the cable to Port 1", 1], ["Add another spin block", 0, "The Brain would still send it to Port 1. Where is the cable?"], ["Make the wait longer", 0, "Waiting won’t help. Compare the port in the name with the cable."]], h: ["The name Motor1 tells you a port.", "VEXcode sends the command to Port 1."] }];
  let mode = "t", bag = { t: [], b: [] }, cur, step, done = 0, raf = 0, hi = -1;
  box.innerHTML = `<div class="pr__tabs" role="group" aria-label="Kind of problem"><button type="button" data-m="t" aria-pressed="true">Be the Brain</button><button type="button" data-m="b" aria-pressed="false">Find the bug</button></div>
    <p class="pr__q" aria-live="polite"></p><div class="pr__two"><canvas class="pr__prog" width="530" height="400" role="img"></canvas><canvas class="pr__door" width="380" height="180" role="img" aria-label="A door with an LED and a sensor"></canvas></div><div class="pr__steps"></div>
    <div class="pr__foot"><button type="button" class="sim__btn sim__btn--go pr__next">New problem</button><span class="pr__score">0 solved</span></div>`;
  const $ = s => box.querySelector(s), pc = $(".pr__prog"), dc = $(".pr__door"), S = $(".pr__steps");
  const words = a => a.map(b => b.p.map(q => q.h || q.v || q.n || q).join(" ")).join(". ");
  const drawP = () => { const h = M.rows(cur.p, 18).h + 30; if (pc.height !== h) pc.height = h; const c = pc.getContext("2d"); c.clearRect(0, 0, 530, h); M.prog(c, 6, 16, cur.p, 18, hi); };
  const drawD = o => { const c = dc.getContext("2d"); c.clearRect(0, 0, 380, 180); c.save(); c.translate(-90, 8); c.scale(.62, .62); M.S.door(c, 0, Object.assign({ quiet: 1 }, o)); c.restore(); };
  function traceSteps(z) {
    const run = z.P ? "top" : z.E ? "else" : "none", light = z.P ? "on" : z.E ? "off" : z.on ? "on" : "off", at = z.L ? 2 : 1;
    return [
      { t: "Did the sensor find an object?", o: yn, a: z.P ? "yes" : "no", hi: at, no: "Look at the door. Is someone in front of the sensor?", h: ["Look at the picture. Is someone there?"] },
      { t: "Which blocks run now?", o: [["top", "The blocks under “then”"], ["else", "The blocks under “else”"], ["none", "None of them"]], a: run, hi: run === "top" ? at + 1 : run === "else" ? cur.p.length - 1 : at, no: z.P ? "The answer was yes. Which part runs for yes?" : z.E ? "The answer was no. Which part runs for no?" : "The answer was no. Does this program have an else part?", h: [z.P ? "Yes means run the “then” part." : "Look for an else block."] },
      { t: "After that, is the light on or off?", o: [["on", "On"], ["off", "Off"]], a: light, hi: -1, no: run === "none" ? "No LED block ran, so the light stays the way it was." : "Look at the LED block that just ran.", h: ["The light stays the same until a block changes it."] },
      { t: "What happens next?", o: [["again", "It asks the question again"], ["ends", "The program ends"]], a: z.L ? "again" : "ends", hi: z.L ? 1 : -1, no: z.L ? "These blocks are inside a forever loop." : "Is there a loop in this program?", h: ["Look for a loop around the if block."] }];
  }
  function show() {
    const st = cur.steps[step], d = document.createElement("div"); d.className = "pr__s"; let k = 0; const opts = mode === "b" ? shuf(st.o) : st.o;
    d.innerHTML = `<p class="pr__t"><span>${step + 1}</span>${st.t}</p><div class="pr__in">${opts.map(x => `<button type="button" class="pr__opt" data-v="${x[0]}">${x[1]}</button>`).join("")}<button type="button" class="pr__hint">Hint</button></div><p class="pr__fb" aria-live="polite"></p>`;
    S.appendChild(d); const fb = d.querySelector(".pr__fb"), hb = d.querySelector(".pr__hint");
    d.querySelectorAll(".pr__opt").forEach(b => b.onclick = () => {
      if (b.dataset.v !== String(st.a)) { b.disabled = true; fb.className = "pr__fb is-wrong"; fb.textContent = st.why ? st.why[b.dataset.v] : st.no; return; }
      b.classList.add("is-right"); d.classList.add("is-done"); d.querySelectorAll("button").forEach(e => e.disabled = true); hb.remove(); fb.className = "pr__fb is-right"; fb.textContent = "Yes!"; if (st.hi !== undefined) { hi = st.hi; drawP(); }
      step++; step < cur.steps.length ? show() : finish();
    });
    hb.onclick = () => { fb.className = "pr__fb"; fb.textContent = "Hint: " + st.h[Math.min(k++, st.h.length - 1)]; };
  }
  function finish() {
    done++; $(".pr__score").textContent = done + " solved"; const f = document.createElement("div"); f.className = "pr__end"; const z = cur.z;
    f.innerHTML = `<p><strong>${mode === "b" ? "You found it!" : "You traced it!"}</strong> ${mode === "b" ? "Change one thing, download it, and test again." : z.P ? "The light turned on. The door opened, waited, and closed." : z.E ? "The else part set the light to off." : "No blocks ran, so nothing changed."}</p>${mode === "t" && z.P ? '<button type="button" class="sim__btn">Watch the door</button>' : ""}`;
    const b = f.querySelector("button"); if (b) b.onclick = () => { cancelAnimationFrame(raf); let t0; const E = x => Math.max(0, Math.min(1, x)); const g = t => { t0 = t0 || t; const u = (t - t0) / 1000; drawD({ p: 1, open: E(u / .8) - E((u - 3.2) / .8), lit: true }); if (u < 4) raf = requestAnimationFrame(g); }; raf = requestAnimationFrame(g); }; S.appendChild(f);
  }
  function next() {
    cancelAnimationFrame(raf); step = 0; hi = -1; S.innerHTML = ""; if (!bag[mode].length) bag[mode] = shuf(mode === "t" ? TR : BUG); const z = bag[mode].pop();
    if (mode === "t") { cur = { z, p: prog(z.L, z.E) }; cur.steps = traceSteps(z); $(".pr__q").innerHTML = `The Brain gets to the <b>if</b> block. ${z.P ? "<b>Someone is</b> at the door." : "<b>No one is</b> at the door."} The light is <b>${z.on ? "on" : "off"}</b>.`; drawD({ p: z.P, open: 0, lit: !!z.on }); }
    else { cur = { z, p: z.p }; const o = z.o.map((x, i) => [i, x[0]]); cur.steps = [{ t: "How do you fix it?", o, a: z.o.findIndex(x => x[1]), why: z.o.map(x => x[2]), h: z.h }]; $(".pr__q").innerHTML = `<b>What’s wrong?</b> ${z.s}`; }
    dc.hidden = mode === "b"; pc.setAttribute("aria-label", "Program: " + words(cur.p)); drawP(); show();
  }
  box.querySelectorAll("[data-m]").forEach(b => b.onclick = () => { mode = b.dataset.m; box.querySelectorAll("[data-m]").forEach(q => q.setAttribute("aria-pressed", q === b)); next(); });
  $(".pr__next").onclick = next; next();
})();
