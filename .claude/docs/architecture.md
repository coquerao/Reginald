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
| `cat.js` | his body (`G.rig`): loads `assets/cat.bin`, the skeleton, the fur shader, eyes, lids, brows, teeth, tongue, whiskers, and the springs that move every part |
| `clothes.js` | everything he can wear as real 3D objects that hang on his bones (`G.CLOTHES`), and their shelf pictures |
| `act.js` | how he behaves (`G.cat`): moods, lip shapes, chewing, tasting, dances and about 30 other movements (`Z`) |
| `don.js` | getting dressed (`G.cat.don`): key poses for each kind of clothing, with the thing in his paws |
| `shelf.js` | made by `tools/make_shelf.py`: where each piece of clothing is in `assets/img/shelf.webp` |
| `buddies.js` | eyes and mouths on freshly cut halves |
| `props.js` | the five places, their light, the table (its top is the picture `assets/img/t_PLACE.jpg`, its frame is built in 3D by `FRAME`), the obstacles, the silver dish cover (`G.set`) |
| `stage.js` | the small theatre with its own camera (`G.stage`), used by the opening scene and the dressing room |
| `dressing.js` | the dressing room (`G.dressing`): shelves, shape sliders, spinning and touching him, runway, bath, photo, surprise |
| `play.js` | he plays with the player at the table (`G.play`): taps, strokes, comments on the aim, tricks while you think |
| `game.js` | screens, input, the camera close-up, a run, the tour, the opening scene, the main loop |

Each file wraps itself in `{ }`; the shared names are `Kitchen`, `LINES`, `TASTES`, `WARDROBE`, `VOICE`, `ICON`, `T` (three.js), `G`, `A`, `$`.

## The camera at the table

`G.fit` in game.js works out the tilt and distance for every screen shape, so the table's near corners touch both sides of the screen and the throws sit
right under it. `G.cat.fit` then makes him as big as the space between the score and the table allows. The place pictures (`s_PLACE.jpg`) hold no table.
For tricks at the glass he has a channel `loom` (0 behind the table, 1 filling the screen).

## One throw

`fire(angle, power)` → `K.launch` → the loop calls `K.step` at 90 steps a second and draws between the last two steps → `K` pushes events
(`cut`, `perfect`, `bump`, `swat`, `served`, `full`...) → `events()` in game.js turns them into sound and pictures → `tally()` asks `K.bank`
for the bill → next throw, `won()`, `lost()` or `levelEnd()`.

`mode` says which screen is live: `wake title closet intro talk aim fly clean tally won shop level crown lost end`.

## Reginald

He is a real 3D character with 29 bones. `tools/cat/sculpt.py` blends simple shapes into one smooth body and writes `assets/cat.bin`: points, bone
weights, markings, bare skin, and the length and direction of the fur. His coat is 84,000 real hairs over a painted skin
(`grow`, `HAIRV`, `SKINF` in cat.js): thin leaves of three triangles, grown while the game loads. Never go back to see-through fur layers: they looked like
paper and were slow. Far away or on slower phones there are fewer, wider hairs (`G.lite`, remembered in the save).

Nothing sets a bone directly. Every frame `act.js` fills `M`, a list of wishes ("channels": head turn, jaw, left brow, right paw at x/y/z...), in this order:
standing or at the table, mood, movement, speech, chewing, hitting. `R3.step` lets springs carry each part there, adds breathing, blinking, tail, ears and
belly wobble, and solves the arms and legs so that paws reach the place they were given. So a new movement is one small function in `Z`.

At the table (`table(true)`) he leans towards the camera; on the stage (`table(false)`) he stands upright at the middle of the scene. All clothes and
face parts use rest-pose coordinates: feet at y 0, neck 2.6, eyes 3.9, top of the head 5.0, front is +z.
