---
name: add-clothes
description: Add a hat, glasses, neckwear, face item, fur colour or pattern to Reginald's dressing room.
---
**Clothes:** 1. model it in `tools/blender/clothes.py` as `if I_=='name':` (his head is the parent `H`; the top of the head is `HT`, the front is y ≈ -1.8). 2. Preview: `python3 tools/blender/reginald.py it_name .5`; full size without `.5`; then `python3 tools/blender/convert.py`. 3. Add it to `WARDROBE` in `src/wardrobe.js` with a name `n`, price `p`, face `f` (joy, laugh, dance, smirk, sad, cry, mad, rage, sour) and line `t`.
**Fur or eye colour:** only an entry with a colour `c`. **Pattern:** also a branch in the shader in `src/act.js` (`PATS`) and a swatch `.p-name` in `style.css`.
Then record his line (skill `record-voice`), build, and look at it on at least the faces `dl`, `laugh` and `m2`.
Prices: small jokes 20 to 60 coins, proud pieces 90 to 160, showpieces over 180. A level gives up to 33.
