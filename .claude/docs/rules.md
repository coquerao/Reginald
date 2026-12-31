# Rules and patterns

## Code
- Plain browser JavaScript, no frameworks. three.js is the only library, and it is kept in `src/vendor/`: nothing is loaded from other sites.
- Rules go in `kitchen.js`/`tour.js`, words in `lines.js`/`wardrobe.js`, pictures of Reginald in `act.js`. Screens only read the rules' state and events.
- New save fields go in the defaults in `engine.js`, so old saves keep working. Anything read from an old saved run needs a fallback.
- Wrap storage in the existing `G.save.put()`; the page can be opened where storage is blocked.
- Performance matters on phones: no new lights, reuse `G.ball()` geometry, dispose what you remove.

## The feel
- **No slow motion, no freeze frames.** Movement is drawn between two physics steps (`G.al`), keep it that way.
- Reginald reacts to how straight the cut was: perfect halves make him melt, crooked ones make him laugh, sulk or explode.
- Movement must flow: no pops, no snapping back. `python3 tests/smooth.py` measures every movement; keep the first number under about 800.
- No silent laughs: every movement in `Z` has sounds in `NOISES` (lines.js), and he makes one by himself when he isn't talking.
- Every reaction needs a face, a sound and a line. Never more than one speech bubble at a time (`quip()` waits, `line()` interrupts).
- He is rude about the food and the cutting, never about the player as a person.
- A tap speeds up eating and the bill. Nothing after a throw may block the player for more than about 5 seconds.
- Respect reduced motion (`calm`) and the Steady arm switch.

## Words and layout
- Short, friendly sentences. Buttons say what happens ("Next level", "Buy it for 60 coins"). Icons on menus always have a word.
- Portrait phones first: check 360×640 and 390×844. Touch targets at least 44 px, text at least 13 px.
- No pressure words, no countdowns, no streaks to protect. Coins are earned by playing and never sold.

## Content
- Original characters, music and art only. Credits for tools and fonts are in `CREDITS.md`; keep it current.
- Suitable for all ages.

## Git
- Feature branches and pull requests into `main`. Rebuild `index.html` in the same commit as `src/` changes.
