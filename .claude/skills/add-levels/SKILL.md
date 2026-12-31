---
name: add-levels
description: Add or change levels, places or goals in the Grand Tour.
---
1. `src/tour.js`: names per place in `NAMES`, lent gifts per level in `LEND`, goals in `K.tour`. A goal is `{ t, n }`; types: score, half, sym, split, kind, pops, bump, fast, warp, swat, combo. New types need `K.did(s, 'type')` in `kitchen.js` and a text in `GOAL`/`GS` in `game.js`.
2. A new place needs a scene in `tools/blender/scenes.py`, its colours in `LIGHT` and `LOOK` in `props.js`, a name in `NAMES` there, a toy in `TOY` in `kitchen.js`, two greeting lines and a music layer.
3. `node tests/tour.js bake`, then `node tests/tour.js`: no level may be listed as a problem.
4. One new idea per level. The first star should be fair; the third is for showing off.
