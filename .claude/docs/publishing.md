# Publishing

## GitHub Pages
The page is https://coquerao.github.io/Reginald/ and GitHub serves it straight from the top folder of `main`, so `index.html` must be rebuilt and committed with every change.
Setting (once): **Settings → Pages → Deploy from a branch → main, / (root)**. `.nojekyll` keeps GitHub from processing the files.
Address: https://coquerao.github.io/Reginald/

## Docker (local, or next to Toy Trucker)
`docker compose up -d` serves the game at http://localhost:8098 with nginx (`deploy/web.conf`).
To host it at inpulsegaming.com/reginald/ like Flopera, follow "A game with its own repository" in Toy Trucker's deploy.md.

## iOS and Android
`app/` wraps the game with Capacitor 8, as in Toy Trucker. `cd app && npm install && npm run build` fills `app/www`; then once
`npx cap add ios` / `npx cap add android`, and `npm run sync` after each change. **Not built or tested on a device yet.**
Bundle id: `com.inpulseinc.reginald.game` (permanent once it is in a store: confirm it first).

## Statistics and leaderboards
None. The studio's server can host them later: see "Adding a game" in Toy Trucker's server.md.
