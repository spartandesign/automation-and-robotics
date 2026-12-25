/* Built by tools/build.py */
const BOOK = [
 {
  "unit": "Start here",
  "chapters": [
   {
    "n": "GS",
    "title": "How this class works",
    "file": "start-here.html"
   },
   {
    "n": "iPad",
    "title": "Set up your iPad",
    "file": "ipad.html"
   },
   {
    "n": "Plan",
    "title": "Plan and debug",
    "file": "toolkit.html"
   }
  ]
 },
 {
  "unit": "Lesson 1 · Automating Mechanisms",
  "chapters": [
   {
    "n": "1.1",
    "title": "Welcome Interns!",
    "file": "a1-1.html"
   },
   {
    "n": "1.2",
    "title": "On the Move",
    "file": "a1-2.html"
   },
   {
    "n": "1.3",
    "title": "Rescue Mission",
    "file": "a1-3.html"
   },
   {
    "n": "1.4",
    "title": "Robot Shuffle",
    "file": "a1-4.html"
   },
   {
    "n": "1.5",
    "title": "Looping Shuffles",
    "file": "a1-5.html"
   },
   {
    "n": "1.6",
    "title": "Time to Switch Gears",
    "file": "a1-6.html"
   },
   {
    "n": "1.7",
    "title": "It Is Universal",
    "file": "a1-7.html"
   },
   {
    "n": "1.8",
    "title": "Bevel Up",
    "file": "a1-8.html"
   },
   {
    "n": "1.9",
    "title": "Purposeful Design",
    "file": "p1-9.html"
   }
  ]
 },
 {
  "unit": "Lesson 2 · Sensors & Systems",
  "chapters": [
   {
    "n": "2.1",
    "title": "Makes Sense",
    "file": "a2-1.html"
   },
   {
    "n": "2.2",
    "title": "Color Coded",
    "file": "a2-2.html"
   },
   {
    "n": "2.3",
    "title": "Follow Me",
    "file": "a2-3.html"
   },
   {
    "n": "2.4",
    "title": "End of the Line",
    "file": "a2-4.html"
   },
   {
    "n": "2.5",
    "title": "Helping Hand",
    "file": "p2-5.html"
   }
  ]
 },
 {
  "unit": "Lesson 3 · Create & Automate",
  "chapters": [
   {
    "n": "3.1",
    "title": "Show Your Skills",
    "file": "p3-1.html"
   }
  ]
 },
 {
  "unit": "Reference",
  "chapters": [
   {
    "n": "Code",
    "title": "Starter code",
    "file": "starter-code.html"
   },
   {
    "n": "VR",
    "title": "Virtual robot practice",
    "file": "virtual-robot.html"
   },
   {
    "n": "📥",
    "title": "Turn it in on Canvas",
    "file": "turn-in.html"
   },
   {
    "n": "📝",
    "title": "Get ready for the tests",
    "file": "tests.html"
   },
   {
    "n": "A–Z",
    "title": "Glossary",
    "file": "glossary.html"
   }
  ]
 },
 {
  "unit": "Build guides",
  "chapters": [
   {
    "n": "🔧",
    "title": "1.1 Gear Train",
    "file": "build-1-1.html"
   },
   {
    "n": "🔧",
    "title": "1.2 Add the Motor",
    "file": "build-1-2.html"
   },
   {
    "n": "🔧",
    "title": "1.3 Res-Q-Bot",
    "file": "build-1-3.html"
   },
   {
    "n": "🔧",
    "title": "1.4 Add a Bumper Switch",
    "file": "build-1-4.html"
   },
   {
    "n": "🔧",
    "title": "1.7 Double Universal Joint",
    "file": "build-1-7.html"
   },
   {
    "n": "🔧",
    "title": "1.8 Bevel Gears",
    "file": "build-1-8.html"
   },
   {
    "n": "🔧",
    "title": "2.3 Cam and Follower",
    "file": "build-2-3.html"
   }
  ]
 }
];
(function () {
  const current = document.body.getAttribute("data-chapter");
  const flat = BOOK.flatMap(u => u.chapters);

  // ----- Sidebar -----
  const toc = document.getElementById("toc");
  if (toc) {
    let html = `<p class="toc__head">Contents</p>`;
    html += `<div class="toc__unit"><a href="index.html"${current === "index" ? ' aria-current="page"' : ""}><span class="num">▣</span><span>Cover &amp; overview</span></a></div>`;
    for (const u of BOOK) {
      html += `<div class="toc__unit"><span class="unit-label">${u.unit}</span>`;
      for (const c of u.chapters) {
        const isCur = String(c.n) === current;
        const numTxt = typeof c.n === "number" ? String(c.n).padStart(2, "0") : c.n;
        if (c.file) {
          html += `<a href="${c.file}"${isCur ? ' aria-current="page"' : ""}><span class="num">${numTxt}</span><span>${c.title}</span></a>`;
        } else {
          html += `<span class="dim"><span class="num">${numTxt}</span><span>${c.title}</span></span>`;
        }
      }
      html += `</div>`;
    }
    toc.innerHTML = html;
  }

  // ----- Prev / next pager -----
  const pager = document.getElementById("pager");
  if (pager && current !== "index") {
    const idx = flat.findIndex(c => String(c.n) === current);
    const prev = idx > 0 ? flat[idx - 1] : null;
    const next = idx >= 0 && idx < flat.length - 1 ? flat[idx + 1] : null;
    let html = "";
    if (prev && prev.file) {
      html += `<a class="prev" href="${prev.file}"><span class="dir">← Previous</span><span class="name">${prev.n} ${prev.title}</span></a>`;
    } else { html += `<span class="ph"></span>`; }
    if (next && next.file) {
      html += `<a class="next" href="${next.file}"><span class="dir">Next →</span><span class="name">${next.n} ${next.title}</span></a>`;
    } else if (next) {
      html += `<span class="ph"></span>`;
    }
    pager.innerHTML = html;
  }

  // ----- Mobile menu toggle -----
  const btn = document.getElementById("menuBtn");
  if (btn && toc) {
    btn.addEventListener("click", () => toc.classList.toggle("open"));
  }
})();
