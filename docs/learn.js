/* learn.js: listen bar and self-check quiz, from Model & Make. Nothing is saved or sent. */
(function () {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

  // ---------- 1. Listen bar ----------
  $$(".listen").forEach(el => {
    const src = el.dataset.src, min = el.dataset.min;
    el.innerHTML = `<div class="listen__head"><span class="listen__ic" aria-hidden="true">🔊</span>
      <strong>Listen to this activity</strong>${min ? `<span class="listen__len">about ${esc(min)} min</span>` : ""}</div>
      <audio controls preload="none" src="${esc(src)}"></audio>
      <div class="listen__speed" role="group" aria-label="Playback speed">
        <span>Speed:</span>
        <button type="button" data-r="0.85">Slower</button>
        <button type="button" data-r="1" aria-pressed="true">Normal</button>
        <button type="button" data-r="1.2">Faster</button>
      </div>`;
    const a = $("audio", el);
    $$(".listen__speed button", el).forEach(b => b.addEventListener("click", () => {
      a.playbackRate = +b.dataset.r;
      $$(".listen__speed button", el).forEach(x => x.setAttribute("aria-pressed", x === b));
    }));
  });

  // ---------- 2. Self-check quiz ----------
  $$(".quiz").forEach((el, qi) => {
    let items;
    try { items = JSON.parse($("script", el).textContent); } catch (e) { return; }
    const first = new Array(items.length).fill(null);
    let html = `<p class="quiz__intro">Tap an answer. You'll see right away if it's right, and why. Wrong answers are OK — try again.</p>`;
    items.forEach((it, i) => {
      html += `<fieldset class="quiz__q" data-i="${i}"><legend><span class="quiz__n">${i + 1}</span> ${it.q}</legend>
        <div class="quiz__opts">${it.options.map((o, j) =>
          `<button type="button" class="quiz__opt" data-j="${j}"><span class="quiz__l">${"ABCD"[j]}</span><span>${o}</span></button>`).join("")}</div>
        <p class="quiz__fb" aria-live="polite"></p></fieldset>`;
    });
    html += `<div class="quiz__foot"><span class="quiz__score" aria-live="polite"></span>
      <button type="button" class="sim__btn quiz__reset">Start over</button></div>`;
    const box = document.createElement("div"); box.innerHTML = html; el.appendChild(box);

    const score = () => {
      const done = first.filter(x => x !== null).length;
      const right = first.filter(x => x === true).length;
      $(".quiz__score", el).textContent = done === items.length
        ? `You got ${right} of ${items.length} right on the first try. ${right === items.length ? "Nice work!" : "Reread the parts you missed, then try again."}`
        : `${done} of ${items.length} answered`;
    };
    $$(".quiz__q", el).forEach(fs => {
      const i = +fs.dataset.i, it = items[i];
      $$(".quiz__opt", fs).forEach(b => b.addEventListener("click", () => {
        if (fs.classList.contains("is-done")) return;
        const j = +b.dataset.j, ok = j === it.answer;
        if (first[i] === null) first[i] = ok;
        const fb = $(".quiz__fb", fs);
        if (ok) {
          b.classList.add("is-right"); fs.classList.add("is-done");
          $$(".quiz__opt", fs).forEach(x => x.disabled = true);
          fb.className = "quiz__fb is-right"; fb.innerHTML = `<strong>Yes!</strong> ${it.why}`;
        } else {
          b.classList.add("is-wrong"); b.disabled = true;
          fb.className = "quiz__fb is-wrong"; fb.innerHTML = `<strong>Not quite.</strong> ${it.hint || "Look again and try another answer."}`;
        }
        score();
      }));
    });
    $(".quiz__reset", el).addEventListener("click", () => {
      first.fill(null);
      $$(".quiz__q", el).forEach(fs => {
        fs.classList.remove("is-done");
        $$(".quiz__opt", fs).forEach(x => { x.disabled = false; x.classList.remove("is-right", "is-wrong"); });
        const fb = $(".quiz__fb", fs); fb.className = "quiz__fb"; fb.textContent = "";
      });
      score();
    });
    score();
  });
})();
