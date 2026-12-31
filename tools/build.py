#!/usr/bin/env python3
"""Bundle src/*.js, src/style.css and src/template.html into index.html (no build tools needed).

  python3 tools/build.py              the web build -> index.html (and stamps sw.js)
  python3 tools/build.py out.html     same, to another file (sw.js untouched)
  python3 tools/build.py out.html --app   the iOS/Android build (tools/build_app.sh runs this)
Pictures, sounds, fonts and three.js stay separate files in assets/, so the page itself starts quickly.
"""
import argparse, hashlib, os, re, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SRC = os.path.join(ROOT, 'src')
ORDER = ['kitchen.js', 'tour.js', 'lines.js', 'wardrobe.js', 'voice.js', 'icons.js', 'shelf.js', 'engine.js', 'food.js', 'cat.js', 'clothes.js', 'act.js', 'don.js', 'buddies.js', 'props.js', 'stage.js', 'dressing.js', 'play.js', 'game.js']
ap = argparse.ArgumentParser(); ap.add_argument('dst', nargs='?'); ap.add_argument('--app', action='store_true'); a = ap.parse_args()
read = lambda *p: open(os.path.join(SRC, *p), encoding='utf-8').read()
js = '\n'.join(read(f) for f in ORDER); tpl = read('template.html'); assert '/*__GAME__*/' in tpl and '/*__CSS__*/' in tpl
out = tpl.replace('/*__CSS__*/', read('style.css')).replace('/*__GAME__*/', js.replace('</script', '<\\/script'))
if a.app: out = out.replace('<title>', '<script src="capacitor.js"></script>\n<title>', 1)
os.makedirs(os.path.join(ROOT, 'assets', 'fonts'), exist_ok=True)
for f in os.listdir(os.path.join(SRC, 'fonts')): shutil.copy(os.path.join(SRC, 'fonts', f), os.path.join(ROOT, 'assets', 'fonts', f))
shutil.copy(os.path.join(SRC, 'vendor', 'three.min.js'), os.path.join(ROOT, 'assets', 'three.min.js'))
dst = a.dst or os.path.join(ROOT, 'index.html'); open(dst, 'w', encoding='utf-8').write(out); print('wrote', dst, len(out) // 1024, 'KB', '(app build)' if a.app else '')
if not a.dst:                                                            # a new version number, so that installed copies pick up the new game
    h = hashlib.sha1(out.encode()); base = os.path.join(ROOT, 'assets')
    for d, _, fs in sorted(os.walk(base)):
        for f in sorted(fs): h.update(open(os.path.join(d, f), 'rb').read())
    p = os.path.join(ROOT, 'sw.js'); s = open(p, encoding='utf-8').read(); n = re.sub(r"const VERSION = '[^']*';", f"const VERSION = '{h.hexdigest()[:10]}';", s, count=1)
    if n != s: open(p, 'w', encoding='utf-8').write(n)
    print('service worker version', h.hexdigest()[:10])
