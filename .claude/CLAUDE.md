# Sir Reginald Is Not Impressed: project guide

A funny 3D arcade game for one thumb. You throw a pizza wheel around a table, cut desserts as exactly in half as you can, and feed
Sir Reginald, a furious cat food critic. Plain JavaScript and WebAudio like Toy Trucker, plus one library: three.js r160
(`src/vendor/three.min.js`), because this game is 3D. It runs from static files, saves on the device only, and has no server.

Read the doc that matches the task before changing anything:

- @docs/architecture.md: how the code is laid out, the build, where things live
- @docs/rules.md: the rules and patterns every change must follow (read this one always)
- @docs/design.md: what the game is, what makes it fun, the levels, gifts, wardrobe and balance goals
- @docs/testing.md: every test and when to run it
- @docs/publishing.md: GitHub Pages, Docker, and the iOS/Android wrapper

## The six rules that break things most often

1. **Never edit `index.html` by hand.** It is built from `src/` by `python3 tools/build.py`. Commit both together.
2. **`src/kitchen.js` and `src/tour.js` are pure rules.** No drawing, no `document`, no `Math.random()`: they use the run's own seeded
   numbers (`s.R`), so today's table is the same for everybody and the bots can play them in Node.
3. **A gold line is a promise.** Whatever the aim shows as a perfect half must be one. Run `node tests/rules.js` after touching the rules.
4. **No slow motion.** The wheel always moves at its real speed. Use sound, stars, shake and Reginald's face for big moments.
5. **Text he says is recorded.** Changing a line in `src/lines.js` or `src/wardrobe.js` means running `tools/voice.py` and then `tools/lips.py`, otherwise he only meows it.
6. **No pressure on the player:** no timers to come back, no streak guilt, nothing for sale, nothing random behind coins.

## Everyday commands

```bash
python3 tools/build.py                # rebuild index.html after editing src/
python3 -m http.server 8125           # play at http://localhost:8125
node tests/rules.js                   # perfect halves are kept, no throw lasts for ever
node tests/tour.js                    # every star in all 60 levels can be won
node tests/balance.js                 # how far random, casual, decent and expert players get in Endless dinner
python3 tests/touch.py 390 844 phone  # plays with real touches in Chromium
python3 tools/cat/sculpt.py           # rebuild his body after changing its shape
python3 tools/make_trailer.py         # film the demo video from the game
```

Testing agents live in `.claude/agents/`: playtester, game-designer, ux-reviewer, market-reviewer and balance-tester. Use them after a big change,
one browser at a time.
