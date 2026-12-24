/* Sections open and close with a tap. Same idea as the Innovators & Makers book. With no JavaScript, everything stays open. */
(function () {
  if (!/^(\d|Code|iPad|Plan|VR)/.test(document.body.dataset.chapter || "")) return;
  const art = document.querySelector("article.prose"); if (!art) return;
  const kids = [...art.children], groups = []; let g = null;
  kids.forEach(k => {
    const inner = k.tagName === "SECTION" && !k.classList.contains("mission") && k.firstElementChild && k.firstElementChild.tagName === "H2";
    if (k.tagName === "H2") { g = { h: k, body: [] }; groups.push(g); }
    else if (inner) { groups.push({ h: k.firstElementChild, body: [...k.childNodes].slice([...k.childNodes].indexOf(k.firstElementChild) + 1), sec: k }); g = null; }
    else if (g) g.body.push(k);
  });
  if (groups.length < 5) return;
  const key = "ar-open-" + location.pathname.split("/").pop(); let saved = null;
  try { saved = JSON.parse(localStorage.getItem(key)); } catch (e) {}
  const isPlan = h => /^Step-by-step plan/.test(h.textContent), hasPlan = groups.some(x => isPlan(x.h)), items = [];
  const save = () => { try { localStorage.setItem(key, JSON.stringify(items.filter(i => !i.body.hidden).map(i => i.id))); } catch (e) {} };
  const all = document.createElement("button"); all.type = "button"; all.className = "fold-all";
  const label = () => { all.textContent = items.every(i => !i.body.hidden) ? "Close all sections" : "Open all sections"; };
  groups.forEach((x, n) => {
    const id = x.h.textContent.trim().toLowerCase().replace(/[^a-z0-9]+/g, "-"), body = document.createElement("div"), b = document.createElement("button");
    body.className = "fold__b"; body.id = "fold-" + n; x.h.after(body); body.append(...x.body);
    b.type = "button"; b.className = "fold"; b.setAttribute("aria-controls", body.id); b.append(...x.h.childNodes); x.h.append(b); x.h.classList.add("fold__h");
    const it = { id, body, h: x.h, sec: x.sec, set(on) { body.hidden = !on; b.setAttribute("aria-expanded", on); if (!on) body.querySelectorAll("video").forEach(v => v.pause()); label(); } };
    b.addEventListener("click", () => { it.set(body.hidden); save(); });
    items.push(it); it.first = saved ? saved.includes(id) : hasPlan ? isPlan(x.h) : n === 0;
  });
  items.forEach(i => i.set(i.first));
  items[0].h.closest("article.prose > *").before(all);
  all.addEventListener("click", () => { const on = !items.every(i => !i.body.hidden); items.forEach(i => i.set(on)); save(); });
  function show(hash) {
    let t = null; try { t = hash.length > 1 && document.getElementById(decodeURIComponent(hash.slice(1))); } catch (e) {}
    if (!t) return;
    items.forEach(i => { if (i.h === t || i.sec === t || i.body.contains(t)) i.set(true); });
    save(); t.scrollIntoView({ behavior: "instant", block: "start" });
  }
  document.addEventListener("click", e => { const a = e.target.closest('a[href^="#"]'); if (a) { e.preventDefault(); history.pushState(null, "", a.getAttribute("href")); show(location.hash); } });
  addEventListener("popstate", () => show(location.hash)); addEventListener("hashchange", () => show(location.hash));
  show(location.hash); addEventListener("load", () => show(location.hash));
  let was = [];
  addEventListener("beforeprint", () => { was = items.filter(i => i.body.hidden); was.forEach(i => i.set(true)); });
  addEventListener("afterprint", () => was.forEach(i => i.set(false)));
})();
