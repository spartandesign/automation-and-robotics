/* Trace a program one block at a time. Data comes from the page. */
document.querySelectorAll(".tracer").forEach(function (el) {
  var D = JSON.parse(el.querySelector("script").textContent), n = 0, q = function (s) { return el.querySelector(s); }, tb = q("tbody"), ring = q(".trace__ring"), img = q("img"), say = q(".sim__say");
  function draw() {
    tb.innerHTML = D.rows.slice(0, n).map(function (r) { return "<tr><td>" + r[0] + "</td><td>" + r[1] + "</td><td" + (r[2] === "Yes" ? "" : ' class="bad"') + ">" + r[2] + "</td></tr>"; }).join("");
    var r = n ? D.rows[n - 1][3] : null; ring.hidden = !r;
    if (r) { ring.style.left = r[0] / D.w * 100 + "%"; ring.style.top = r[1] / D.h * 100 + "%"; ring.style.width = r[2] / D.w * 100 + "%"; ring.style.height = r[3] / D.h * 100 + "%"; }
    say.innerHTML = n === 0 ? D.start : n >= D.rows.length ? D.end : "Row " + n + " of " + D.rows.length + ". What does the next block do? Say it, and then check.";
    q("[data-t=next]").disabled = n >= D.rows.length; q("[data-t=back]").disabled = n === 0;
  }
  q("[data-t=next]").onclick = function () { n++; draw(); }; q("[data-t=back]").onclick = function () { n--; draw(); }; q("[data-t=again]").onclick = function () { n = 0; draw(); };
  draw();
});
