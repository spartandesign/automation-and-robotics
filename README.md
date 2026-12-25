# Automation & Robotics, Period 4

Student guide for Automation & Robotics at Mary R. Stauffer Middle School. Live site: https://spartandesign.github.io/automation-and-robotics/

It follows the Model & Make format: listen, watch, try it, check. This site is the students' main guide. Canvas holds the due dates, Docs, PLTW files and turn-in. The teacher reviews myPLTW in class.

- `docs/`: the site (GitHub Pages)
- `tools/build.py`: rebuilds every page. Content is in `tools/book.py` (mission cards, plans, grading tables, quizzes), `tools/pilot.py` (research, animations, terms), `tools/data.py` (dates, points, Evidence Doc parts), and `tools/glossary.py`.
- `tools/video/`: scripts for the videos and read-alouds

**Keep out of this repository:** PLTW files, test questions, answer keys, class join codes, and student work. The self-check quizzes are original practice questions, and their answers can be seen in the page code.

`tools/cad/` makes the 3D build models: `parts.py` (simplified parts), one file per build, `steps.py` (the words), and `viewer.js` (bundled with three.js, MIT license, into `docs/asm3d.js` using esbuild). The models are our own and are not official VEX CAD.

`tools/cad/official.py` turns VEX's own STEP parts (kept outside this repo, used with permission) into `docs/models/g1-1.json`. Never add the STEP files here.

`tools/buildguide.py` holds the animated 1.1 build guide (words, order, timing). `tools/cad/player.js` plays it. After a change: bundle with esbuild, run `build.py`, then `tools/cad/shots.py` (pictures and PDF) and `buildguide.py` (voice).
