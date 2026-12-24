/* practice.js: spoken word cards, and gear problems that check each step. Nothing is saved or sent. */
(function () {
  let au; document.querySelectorAll("[data-word]").forEach(b => b.addEventListener("click", () => { if (au) au.pause(); au = new Audio(b.dataset.word); au.play(); }));
  const box = document.getElementById("practice-tool"); if (!box || !window.M) return;
  const gcd = (a, b) => b ? gcd(b, a % b) : a, say = (a, b) => a > b ? "slower" : a < b ? "faster" : "same";
  // [driving, driven]. Left out on purpose: the pairs in the Evidence Doc, the video, the examples and the self-check.
  const RAT = [[12, 48], [36, 12], [20, 60], [60, 20], [16, 32], [30, 15], [20, 20], [15, 45], [24, 48], [40, 10], [36, 24], [24, 36], [36, 48], [60, 36], [40, 60], [48, 36], [50, 30]];
  const PICK = [["A pinwheel", 60, 180], ["A store sign", 200, 50], ["A display table", 100, 50], ["A bubble machine", 80, 320], ["A toy crane", 150, 30], ["A spinning top", 90, 270], ["A toy train wheel", 180, 60], ["A salad spinner", 50, 250]];
  const shuf = a => a.map(x => [Math.random(), x]).sort((p, q) => p[0] - q[0]).map(x => x[1]);
  let bag = { r: [], p: [] }, mode = "r", done = 0, cur, step, tries, hint, ang = 0, raf = 0;
  box.innerHTML = `<div class="pr__tabs" role="group" aria-label="Kind of problem"><button type="button" data-m="r" aria-pressed="true">Find the ratio</button><button type="button" data-m="p" aria-pressed="false">Choose the gears</button></div>
    <p class="pr__q" aria-live="polite"></p><canvas width="760" height="344" role="img"></canvas><div class="pr__steps"></div>
    <div class="pr__foot"><button type="button" class="sim__btn sim__btn--go pr__next">New problem</button><span class="pr__score">0 solved</span></div>`;
  const $ = s => box.querySelector(s), cx = $("canvas").getContext("2d"), S = $(".pr__steps");
  const draw = () => { cx.clearRect(0, 0, 760, 344); M.S.ratio(cx, ang, { a: cur.a, b: cur.b }); };
  const spin = () => { cancelAnimationFrame(raf); ang = 0; const end = cur.b > cur.a ? cur.b / gcd(cur.a, cur.b) : 2, T = Math.max(3, end * 1.4) * 1000; let t0; const f = t => { t0 = t0 || t; const u = Math.min(1, (t - t0) / T); ang = end * u; draw(); if (u < 1) raf = requestAnimationFrame(f); }; raf = requestAnimationFrame(f); };
  const num = l => `<input type="text" inputmode="numeric" maxlength="3" autocomplete="off" aria-label="${l}">`;
  const pickBtns = o => o.map(x => `<button type="button" class="pr__opt" data-v="${x[0]}">${x[1]}</button>`).join("");
  const SEL = l => `<select aria-label="${l}"><option value="">pick</option>${[12, 24, 36, 48, 60].map(n => `<option>${n}</option>`).join("")}</select>`;

  function ratioSteps() {
    const { a, b } = cur, g = gcd(a, b), x = b / g, y = a / g, sp = say(b, a);
    return [
      { t: "Write the ratio from teeth.", h: `${num("Driven gear teeth")} <b>:</b> ${num("Driving gear teeth")}`, ans: `${b} : ${a}`,
        hints: ["Which gear gets pushed? That one goes first.", `Driven goes first. The driven gear has ${b} teeth.`],
        ck: v => v[0] === b && v[1] === a ? "" : v[0] === a && v[1] === b ? "Those are the right numbers, but they’re flipped. The driven gear goes first." : v[0] / v[1] === b / a ? "You already reduced it. For this step, write the teeth you count." : "Check the number of teeth under each gear in the picture." },
      { t: "Reduce it.", h: `${num("First number")} <b>:</b> ${num("Second number")}`, ans: `${x} : ${y}`,
        hints: g === 1 ? ["Nothing divides both."] : ["What number divides both sides evenly?", `Divide both sides by ${g}.`],
        ck: v => v[0] === x && v[1] === y ? "" : v[0] * y === v[1] * x && v[0] ? "That’s equal, but you can divide again." : v[0] === y && v[1] === x ? "You flipped it. Keep the same order as step 1." : "Divide both sides by the same number." },
      { t: "How does the output turn?", opts: [["faster", "Faster"], ["slower", "Slower"], ["same", "Same speed"]], ans: sp,
        hints: ["Which gear is bigger, the driving gear or the driven gear?", "A bigger driven gear needs more teeth pushed to go around once."],
        no: "Look at the driven gear. Is it bigger or smaller than the driving gear?" },
      { t: "What happens to the output torque?", opts: [["more", "More"], ["less", "Less"], ["same", "Same"]], ans: sp === "slower" ? "more" : sp === "faster" ? "less" : "same",
        hints: ["Speed and torque trade places.", "Think about the two lifts. Did the slow one lift more or less?"], no: "Speed and torque trade places. What did the speed do?" }];
  }
  function pickSteps() {
    const [, m, n] = cur.p, up = n > m, k = up ? n / m : m / n;
    return [
      { t: "Does the output need to be faster or slower than the motor?", opts: [["faster", "Faster"], ["slower", "Slower"]], ans: up ? "faster" : "slower", hints: [`Compare ${n} with ${m}.`], no: `The motor turns at ${m} rpm, and you need ${n} rpm. Is ${n} more or less?` },
      { t: `How many times ${up ? "faster" : "slower"}?`, h: `${num("How many times")} times`, ans: String(k), hints: ["Divide the bigger rpm by the smaller rpm.", `${Math.max(m, n)} ÷ ${Math.min(m, n)} = ?`], ck: v => v[0] === k ? "" : `Divide ${Math.max(m, n)} by ${Math.min(m, n)}.` },
      { t: "Pick your gears.", h: `Driving ${SEL("Driving gear teeth")} Driven ${SEL("Driven gear teeth")}`, ans: up ? `driving ${12 * k}, driven 12` : `driving 12, driven ${12 * k}`,
        hints: [up ? "For a faster output, a big gear drives a small gear." : "For a slower output, a small gear drives a big gear.", `One gear needs ${k} times as many teeth as the other. Try starting with 12.`],
        ck: v => { if (!v[0] || !v[1]) return "Pick both gears."; cur.a = v[0]; cur.b = v[1]; ang = 0; draw(); const o = m * v[0] / v[1]; if (Math.abs(o - n) < .01) { cur.math = `${m} ${up ? "×" : "÷"} ${k} = ${n} rpm`; return ""; } return `Those gears give ${o % 1 ? "about " : ""}${Math.round(o)} rpm. That’s too ${o > n ? "fast" : "slow"}. You need ${n}.`; } }];
  }
  function show() {
    const st = cur.steps[step], d = document.createElement("div"); d.className = "pr__s"; tries = 0; hint = 0;
    d.innerHTML = `<p class="pr__t"><span>${step + 1}</span>${st.t}</p><div class="pr__in">${st.opts ? pickBtns(st.opts) : st.h + ' <button type="button" class="sim__btn sim__btn--go pr__ck">Check</button>'}<button type="button" class="pr__hint">Hint</button></div><p class="pr__fb" aria-live="polite"></p>`;
    S.appendChild(d); const fb = d.querySelector(".pr__fb"), hb = d.querySelector(".pr__hint");
    const ok = msg => { d.classList.add("is-done"); d.querySelectorAll("button,input,select").forEach(e => e.disabled = true); hb.remove(); fb.className = "pr__fb is-right"; fb.textContent = msg; step++; if (step < cur.steps.length) { show(); const f = S.lastChild.querySelector("input,.pr__opt,select"); if (f && !matchMedia("(pointer:coarse)").matches) f.focus({ preventScroll: true }); } else finish(); };
    const no = msg => { tries++; fb.className = "pr__fb is-wrong"; fb.textContent = msg + (tries > 2 ? " Tap Hint if you need help." : ""); };
    if (st.opts) d.querySelectorAll(".pr__opt").forEach(b => b.onclick = () => { if (b.dataset.v === st.ans) { b.classList.add("is-right"); ok("Yes!"); } else { b.disabled = true; no(st.no); } });
    else { const go = () => { const v = [...d.querySelectorAll("input,select")].map(e => +e.value.trim()); if (v.some(x => !(x > 0))) { fb.className = "pr__fb is-wrong"; fb.textContent = "Fill in every box with a number."; return; } const w = st.ck(v); w ? no(w) : ok("Yes!"); }; d.querySelector(".pr__ck").onclick = go; d.querySelectorAll("input").forEach(e => e.onkeydown = k => { if (k.key === "Enter") go(); }); }
    hb.onclick = () => { fb.className = "pr__fb"; if (hint < st.hints.length) { fb.textContent = "Hint: " + st.hints[hint++]; if (hint === st.hints.length) hb.textContent = "Show me"; } else { fb.textContent = `The answer is ${st.ans}. Enter it to keep going.`; cur.helped = 1; } };
  }
  function finish() {
    if (!cur.helped) done++; $(".pr__score").textContent = done + " solved";
    const f = document.createElement("div"); f.className = "pr__end"; const x = cur.b / gcd(cur.a, cur.b), y = cur.a / gcd(cur.a, cur.b);
    f.innerHTML = `<p><strong>${cur.helped ? "You finished it. Try another one without “Show me.”" : "You solved it!"}</strong> ${mode === "p" ? "Check: " + cur.math + "." : `The driving gear turns ${x} time${x > 1 ? "s" : ""}, and the driven gear turns ${y} time${y > 1 ? "s" : ""}.`}</p><button type="button" class="sim__btn">Watch it turn</button>`;
    f.querySelector("button").onclick = spin; S.appendChild(f);
  }
  function next() {
    cancelAnimationFrame(raf); ang = 0; step = 0; S.innerHTML = ""; if (!bag[mode].length) bag[mode] = shuf(mode === "r" ? RAT : PICK); const x = bag[mode].pop();
    if (mode === "r") { cur = { a: x[0], b: x[1] }; cur.steps = ratioSteps(); $(".pr__q").innerHTML = `The driving gear has <b>${x[0]}</b> teeth. The driven gear has <b>${x[1]}</b> teeth.`; $("canvas").setAttribute("aria-label", `A ${x[0]}-tooth gear driving a ${x[1]}-tooth gear`); }
    else { cur = { a: 24, b: 24, p: x }; cur.steps = pickSteps(); $(".pr__q").innerHTML = `The motor turns at <b>${x[1]} rpm</b>. ${x[0]} has to turn at <b>${x[2]} rpm</b>. Which gears work?`; $("canvas").setAttribute("aria-label", "The gears you pick show here"); }
    draw(); show();
  }
  box.querySelectorAll("[data-m]").forEach(b => b.onclick = () => { mode = b.dataset.m; box.querySelectorAll("[data-m]").forEach(q => q.setAttribute("aria-pressed", q === b)); next(); });
  $(".pr__next").onclick = next; next();
})();
