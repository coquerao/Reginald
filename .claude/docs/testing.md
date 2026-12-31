# Tests

Node (nothing to install):

| Command | Checks | Run after |
|---|---|---|
| `node tests/rules.js` | gold lines keep their promise, the longest throw ends, gentle throws are worth it | any rules change |
| `node tests/tour.js` | plays all 60 levels: every star possible, first star fair (`-v` lists all) | rules, levels, gifts |
| `node tests/tour.js bake` | measures new score targets and writes them into `src/tour.js` | a change in scoring |
| `node tests/balance.js` (or `node tests/balance.js 2400,7500,...` to try other targets) | how far four kinds of bot get in Endless dinner | scoring, gifts, targets |

Browser (Python Playwright: `pip install playwright && playwright install chromium`), with `python3 -m http.server 8125` running in the repo root:

| Command | Checks |
|---|---|
| `python3 tests/touch.py 390 844 phone` | real touches: throws, glove, spin, gifts, end screen, page errors. Try 360 640 too |
| `python3 tests/shot.py tests/play/SCRIPT.js /tmp/out_ 390 844 1` | steps the game frame by frame and takes pictures. Scripts: `opening` (the first scene), `dressing` (runway, bath, photo, sliders), `everything` (puts on every item, then plays a full Endless run), `dressed` (what he puts on stays on in every game), `courses` (eleven Endless courses), `speed` (no slow motion), `taps` (tap him until he sees stars), `tricks` (his games at the table) |

| `python3 tests/zoom.py` | quick taps and pinching never zoom the page, and no tap is lost |
| `python3 tests/smooth.py` | watches his paws, elbows and head 60 times a second in every movement and lists the jerkiest first |

In a script, `adv(seconds)` moves time, `nap(ms)` waits for loading, `snap('name')` takes a picture and `G.dev` reaches the game.
CSS animations and confetti run in real time, so they can look stuck in stepped pictures. Software 3D is slow: one browser at a time.
