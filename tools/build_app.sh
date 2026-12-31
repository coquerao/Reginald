#!/usr/bin/env bash
# Fills app/www with the game for the iOS and Android apps (run by `npm run build` in app/).
set -euo pipefail
cd "$(dirname "$0")/.."
rm -rf app/www && mkdir -p app/www
python3 tools/build.py app/www/index.html --app
cp -r assets icons manifest.webmanifest app/www/
cp app/node_modules/@capacitor/core/dist/capacitor.js app/www/capacitor.js
echo "app/www is ready"
