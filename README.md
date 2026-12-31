# 😾 Sir Reginald Is Not Impressed

<img src="icons/icon-512.png" alt="Sir Reginald, a grumpy blue cat with a monocle" width="130" align="right">

**Cut it in half. Feed the cat. Try to impress him.**

Throw a pizza wheel around a table of cakes, melons and jellies. It bounces off the walls and slices everything it meets. Cut a dessert
**exactly in half** and your score multiplies. Then Sir Reginald, the fussiest food critic alive, eats it all and tells you what he thinks.

▶ **Play it here: https://coquerao.github.io/Reginald/** (phone or computer, no download)

🎬 **Watch the demo video:** [coquerao.github.io/Reginald/media/reginald-demo.mp4](https://coquerao.github.io/Reginald/media/reginald-demo.mp4)

![Sir Reginald introduces himself](docs/screenshots/hello.jpg)

## Screenshots

| | | |
|---|---|---|
| ![A table full of desserts](docs/screenshots/table.jpg) | ![The wheel at work](docs/screenshots/cutting.jpg) | ![Dinner, close up](docs/screenshots/eating.jpg) |
| ![Tap him too often and he threatens to disqualify you](docs/screenshots/dressing.jpg) | ![Splat! He hits the glass](docs/screenshots/outfit.jpg) | ![Dancing on roller skates](docs/screenshots/runway.jpg) |
| ![The moonlit garden](docs/screenshots/garden.jpg) | ![The ice palace](docs/screenshots/ice.jpg) | ![A picnic on the moon](docs/screenshots/moon.jpg) |

## What's in it

- **A cat with a life of his own.** Real 3D fur, ears, eyelids, brows, paws and tail that all move by themselves. He talks with a real voice and matching lips,
  chews, dances, laughs, cries, sulks, grooms himself and hits your wheel back with an oven glove.
- **He plays with you.** While you think, he splats against the glass, starts a staring contest or nudges a cake. Tap him too often and he threatens to disqualify you.
- **A dressing room.** 92 things to wear in 11 kinds (most of them free), from a top hat to a rubber duck, balloons or invisible fur, plus sliders for his belly, ears, fluff and voice.
  Spin him with your finger, tickle him, give him a bath, send him down the runway or take his picture. Usually he lets you. Sometimes he throws the hat away.
- **60 levels in five places**, each with three stars: a patisserie, a moonlit garden, a royal banquet, an ice palace and the moon.
- **Endless dinner**: nine courses that get harder, with gifts that combine into secret recipes. **Today's table** is the same for everybody.
- **Fair by design.** The aim never lies about a perfect half, every star can be won, coins only come from playing, and nothing is for sale.

## Run it on your computer

```bash
python3 tools/build.py          # builds index.html from src/
python3 -m http.server 8125     # then open http://localhost:8125
```
or `docker compose up -d` and open http://localhost:8098.

| Folder | What |
|---|---|
| `src/` | the game: plain JavaScript, WebAudio and three.js, no build tools needed |
| `assets/` | sounds, voice, pictures and the sculpted cat |
| `tools/` | builds the page, sculpts the cat, records the voice, makes the music, films the video |
| `tests/` | rules, all 60 levels, balance with four kinds of robot players, real touches |
| `app/` | wrapper for the iPhone and Android apps (Capacitor) |
| `.claude/` | the project guide, skills, and five agents that test the game: playtester, game designer, UX reviewer, market reviewer and balance tester |

Made with the same tools and habits as [Toy Trucker](https://github.com/coquerao/GamePrototype1).

© 2026 Rodrigo L. All rights reserved, see [LICENSE](LICENSE). Fonts, library, voice model and instruments: [CREDITS.md](CREDITS.md).
