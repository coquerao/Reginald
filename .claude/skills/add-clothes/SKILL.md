---
name: add-clothes
description: Add something new for Reginald to wear or a new way for him to move. Use when asked for a new hat, glasses, outfit, shoes, fur, pattern or movement.
---
# Something new for Reginald

1. **The object.** Add a function to its slot in `src/clothes.js` (`hat eyes face neck body back feet hold`). `const a = w.on('head')` picks the bone, then
   `a(geometry, material, place, size, turn)` adds a piece. Use the coordinates he was sculpted in: neck y 2.6, eyes y 3.9, top of the head y 5.0, front +z.
   Parts that dangle: `swing(w, group, strength)`. Anything that moves: `w.tick(dt => ...)`.
2. **The shelf.** Add it to `src/wardrobe.js` with a name, a price in coins, `f` (how he takes it: a mood such as `smirk`, or a movement from `Z` in act.js)
   and `t`, one short funny line in his voice. The picture on the shelf is drawn by the game.
3. **Fur colour or pattern:** a colour in `fur`, or a new branch in `FURF` (cat.js), its name in `PATS`, and a swatch `.p-name` in `style.css`.
4. **A movement:** one function in `Z` (act.js) that says where his parts should be at second `t`. Keep paws outside his face (z above 1.9 in front of it).
5. Record the line: see the record-voice skill. Then `python3 tools/build.py`, `python3 tools/make_shelf.py` for the picture on the shelf, and build again.
6. Look at it from the front, the side and the back, with a big belly and while he dances.
