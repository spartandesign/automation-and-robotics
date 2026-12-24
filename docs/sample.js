/* sample.js: word cards, the sample project's tabs, and "think like an engineer" practice. Nothing is saved or sent. */
(function () {
  let au; document.querySelectorAll("[data-word]").forEach(b => b.addEventListener("click", () => { if (au) au.pause(); au = new Audio(b.dataset.word); au.play(); }));
  document.querySelectorAll("[data-prog]").forEach(cv => { const p = JSON.parse(cv.dataset.prog); cv.height = M.rows(p, 20).h + 34; M.prog(cv.getContext("2d"), 6, 18, p, 20, -1); });
  const sm = document.getElementById("sm");
  if (sm) {
    const t = [...sm.querySelectorAll("[role=tab]")], p = [...sm.querySelectorAll("[role=tabpanel]")], bk = sm.querySelector("[data-s='-1']"), nx = sm.querySelector("[data-s='1']"); let n = 0;
    const go = (k, top) => { p[n].querySelectorAll("[data-do=go]").forEach(b => { if (b.textContent.trim() === "Stop") b.click(); }); n = Math.max(0, Math.min(t.length - 1, k)); t.forEach((x, i) => { x.setAttribute("aria-selected", i === n); x.tabIndex = i === n ? 0 : -1; }); p.forEach((x, i) => x.hidden = i !== n); bk.disabled = n === 0; nx.disabled = n === t.length - 1; if (top) { const y = sm.getBoundingClientRect().top; if (y < 0) scrollBy(0, y - 90); } };
    t.forEach((x, i) => { x.onclick = () => go(i); x.onkeydown = e => { const d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0; if (d) { go(n + d); t[n].focus(); } }; });
    bk.onclick = () => go(n - 1, 1); nx.onclick = () => go(n + 1, 1); go(0);
  }
  const box = document.getElementById("practice-tool"), dt = document.getElementById("practice-data"); if (!box || !dt) return;
  const D = JSON.parse(dt.textContent), shuf = a => a.map(x => [Math.random(), x]).sort((q, r) => q[0] - r[0]).map(x => x[1]); let m = 0, bag = D.map(() => []), done = 0;
  box.innerHTML = `<div class="pr__tabs" role="group" aria-label="Kind of question">${D.map((d, i) => `<button type="button" data-m="${i}" aria-pressed="${!i}">${d[0]}</button>`).join("")}</div><p class="pr__lead"></p><p class="pr__q" aria-live="polite"></p><div class="pr__s"><div class="pr__in"></div><p class="pr__fb" aria-live="polite"></p></div><div class="pr__foot"><button type="button" class="sim__btn sim__btn--go pr__next">Next question</button><span class="pr__score">0 solved</span></div>`;
  const $ = s => box.querySelector(s);
  const next = () => {
    if (!bag[m].length) bag[m] = shuf(D[m][2]); const [q, o, h] = bag[m].pop(), fb = $(".pr__fb"), w = $(".pr__in"); $(".pr__lead").textContent = D[m][1]; $(".pr__q").textContent = q; $(".pr__q").className = "pr__q pr__card"; fb.className = "pr__fb"; fb.textContent = "";
    w.innerHTML = ""; (o.length > 2 ? shuf(o) : o).forEach(x => { const b = document.createElement("button"); b.type = "button"; b.className = "pr__opt"; b.textContent = x[0]; b.dataset.ok = x[1]; w.appendChild(b); b.onclick = () => { if (x[1]) { b.classList.add("is-right"); w.querySelectorAll("button").forEach(e => e.disabled = true); fb.className = "pr__fb is-right"; fb.textContent = "Yes!"; done++; $(".pr__score").textContent = done + " solved"; } else { b.disabled = true; fb.className = "pr__fb is-wrong"; fb.textContent = x[2]; } }; });
    const hb = document.createElement("button"); hb.type = "button"; hb.className = "pr__hint"; hb.textContent = "Hint"; hb.onclick = () => { fb.className = "pr__fb"; fb.textContent = "Hint: " + h; }; w.appendChild(hb);
  };
  box.querySelectorAll("[data-m]").forEach(b => b.onclick = () => { m = +b.dataset.m; box.querySelectorAll("[data-m]").forEach(q => q.setAttribute("aria-pressed", q === b)); next(); });
  $(".pr__next").onclick = next; next();
})();
