"""Turn finished renders into the game's pictures: faces and clothes to WebP, places to JPEG."""
from PIL import Image; import glob, os
S = os.environ.get('ART_OUT', '/tmp/reginald-art'); O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../assets/img')
for f in glob.glob(S + '/hi_*.png'):
    n = os.path.basename(f)[3:-4]; cloth = n.startswith('it_'); im = Image.open(f).convert('RGBA')
    if not cloth: im = im.resize((760, 807), 3)
    im.save(f"{O}/{'w_' + n[3:] if cloth else 'cat_' + n}.webp", quality=86, method=6, alpha_quality=92)
for n in ('shop', 'garden', 'royal', 'ice', 'moon'):
    if os.path.exists(f'{S}/t_{n}.png'): Image.open(f'{S}/t_{n}.png').convert('RGB').resize((700, 1160), 3).save(f'{O}/t_{n}.jpg', quality=88)
for n in ('shop', 'garden', 'royal', 'ice', 'moon'):
    if os.path.exists(f'{S}/s_{n}.png'): Image.open(f'{S}/s_{n}.png').convert('RGB').resize((1440, 1440), 3).save(f'{O}/s_{n}.jpg', quality=86)
