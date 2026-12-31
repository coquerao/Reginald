---
name: build-and-check
description: Build Sir Reginald and run the right tests after a change. Use whenever files in src/ were edited, before committing.
---
1. `python3 tools/build.py` (never edit `index.html`).
2. Rules changed (`kitchen.js`, `tour.js`): `node tests/rules.js && node tests/tour.js`. Scoring or gifts changed: also `node tests/balance.js`, and `node tests/tour.js bake` if targets should move.
3. Screens or Reginald changed: `python3 -m http.server 8125` in the background, then `python3 tests/touch.py 390 844 phone` (must print `errors []`) and `python3 tests/shot.py tests/play/screens.js /tmp/s_ 390 844 1`. Look at the pictures.
4. Texts changed: record them (skill `record-voice`).
5. Commit `src/` and `index.html` together.
