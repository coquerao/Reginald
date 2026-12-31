# Game design

**In one sentence:** cut desserts exactly in half with a ricocheting pizza wheel to please a cat who is impossible to please.

**The hook is symmetry.** Aim until a dessert glows gold: that is a perfect half. Perfect halves multiply the score, wake the two halves up as
cheering twins, and every third one makes Reginald dance. Crooked cuts get laughed at. After each throw the game says how symmetric it was.

## Throwing
- Pull down to aim, further to throw harder. A gentle throw (blue ring) triples perfect halves; a hard one bounces longer.
- Points × mult = the bill. Pieces small enough are eaten at once ("bite-size").
- When the wheel nears Reginald, tap: he hits it back with an oven glove. Each throw starts with one hit, and every perfect half adds one.
- Passing the target is "Served!"; three times the target is a FEAST.

## Modes
| Mode | What |
|---|---|
| **The Grand Tour** | 60 levels, 12 in each of 5 places, 3 throws and 3 stars each. The first star opens the next level. Level 6 of each place is "The One Cut". |
| **Endless dinner** | 9 courses, then encores that never stop getting harder. Pick gifts between courses; two matching gifts make a secret recipe. |
| **Today's table** | the same Endless dinner for everybody that day; the first try counts |
| **Dressing room** | 92 things to wear, which he puts on himself. What he puts on stays on, in every game. 75 are free; 17 special pieces are locked until bought with coins, and a locked piece never goes on. (Trying on things that quietly vanished later felt like a bug.) He may love it, cry, refuse, hide, dodge, swap it or sneeze it off. |

## He plays with you
- **At the table** (`play.js`): while you think he splats against the glass, knocks on the screen, hides and pops up, nudges a dessert (it only wobbles), starts a
  staring contest, drums his paw. Aim at him hard and he ducks; find a gold line and he begs you to let go; take too long or back out and he says so.
  A touch stops any trick at once, so he never gets in the way of a throw.
- **Taps** work at the table and in the dressing room, with several fingers, even while he is busy: he is pushed away from the finger at once. 3 in a row
  surprise him, 7 make him threaten ("Stop! I'll disqualify you!"), 12 make him furious, 16 knock him out with stars, and he gets up again. It stays cartoonish.
- **A long touch** is a stroke: he purrs and denies it. His eyes follow the finger.

Each place brings its own toy: garden bumpers, royal walls, ice pads and portals, moon spinning arms. Syrup appears later.

## Balance goals (Endless dinner, `node tests/balance.js`)
Random players fall around course 5, casual around 6, decent ones around 8 and finish about a quarter of the time.
Tour: a middling player wins the first star in at least 1 of 5 tries, and every star is possible.

## Ideas not built yet
Giant boss desserts on courses 3, 6 and 9; a one-cut daily challenge; sharing the newspaper as a picture; more places and languages.
