"""Draws the small pictures on the dressing-room shelves from the real 3D clothes: assets/img/shelf.webp and src/shelf.js.
Run it after adding or changing clothes (with `python3 -m http.server 8125` running): python3 tools/make_shelf.py"""
import asyncio, base64, io, os, json
from PIL import Image
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); N, COLS = 160, 10
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist']); pg = await b.new_page(viewport={'width': 390, 'height': 844}); await pg.add_init_script('window.__hold=1')
        await pg.goto('http://localhost:8125/index.html'); await pg.wait_for_function("document.querySelector('#loading').hidden", timeout=90000)
        L = await pg.evaluate("Object.entries(G.CLOTHES.I).flatMap(([s,w])=>Object.keys(w).filter(k=>k!=='_').map(k=>[s,k]))"); im = Image.new('RGBA', (N * COLS, N * -(-len(L) // COLS)))
        for i, (s, k) in enumerate(L): d = await pg.evaluate('([s,k])=>G.CLOTHES.thumb(s,k)', [s, k]); im.paste(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).resize((N, N), 3), (i % COLS * N, i // COLS * N))
        im.save(ROOT + '/assets/img/shelf.webp', quality=88, method=6); open(ROOT + '/src/shelf.js', 'w').write('// Made by tools/make_shelf.py: which picture in assets/img/shelf.webp shows which piece of clothing\nconst SHELF = ' + json.dumps({'cols': COLS, 'at': [s + k for s, k in L]}, separators=(',', ':')) + ';\n'); print(len(L), 'pictures,', os.path.getsize(ROOT + '/assets/img/shelf.webp') // 1024, 'KB'); await b.close()
asyncio.run(main())
