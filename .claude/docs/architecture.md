# Architecture

```
src/*.js + style.css + template.html ──tools/build.py──▶ index.html + assets/  ─▶ GitHub Pages / Docker (nginx)
                                                                     └─▶ tools/build_app.sh ─▶ app/www ─▶ Capacitor ─▶ iOS / Android
```

## Game source (src/), in build order

| File | What it holds |
|---|---|
| `kitchen.js` | the rules: table, desserts as 2D polygons, cutting, the wheel, bumpers and pads, gifts, recipes, scoring, `K.dump`/`K.load` |
| `tour.js` | the 60 levels: names, lent gifts, three goals each, targets measured by `tests/tour.js bake` |
| `lines.js`, `wardrobe.js` | everything he says; every piece of clothing with its price, face and line |
| `voice.js` | made by `tools/voice.py`: file, length and mouth shapes of each line |
| `icons.js` | one small SVG per gift |
| `engine.js` | `G` (scene helpers, tweens, `G.wait`, particles, confetti), `G.save` (localStorage key `reginald-1`), `A` (sound) |
| `food.js` | draws all desserts as one batched mesh; a cut face shows the inside, because the material is solid in 3D |
| `act.js` | Reginald (`G.cat`): faces, fur shader, clothes, talking, chewing, dancing, laughing, crying, rage, oven glove |
| `buddies.js` | eyes and mouths on freshly cut halves |
| `props.js` | the five places, their light, the obstacles, the silver dish cover (`G.set`) |
| `game.js` | screens, input, the camera close-up, a run, the tour, the dressing room, the main loop |

Each file wraps itself in `{ }`; the shared names are `Kitchen`, `LINES`, `TASTES`, `WARDROBE`, `VOICE`, `ICON`, `T` (three.js), `G`, `A`, `$`.

## One throw

`fire(angle, power)` → `K.launch` → the loop calls `K.step` at 90 steps a second and draws between the last two steps → `K` pushes events
(`cut`, `perfect`, `bump`, `swat`, `served`, `full`...) → `events()` in game.js turns them into sound and pictures → `tally()` asks `K.bank`
for the bill → next throw, `won()`, `lost()` or `levelEnd()`.

`mode` says which screen is live: `wake title closet intro talk aim fly clean tally won shop level crown lost end`.

## Reginald

A flat picture (one per face, `assets/img/cat_*.webp`, rendered without clothes) on a bendable grid. `bend()` in act.js moves the belly, jaw,
cheeks and swallowed lump, and clothes go through the same function, so they always stay on. Fur colours and patterns are made in the
shader. Close-ups are a crop of the camera (`G.zoom(amount)`), so the background picture stays in place.
