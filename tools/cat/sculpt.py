"""Sculpts Sir Reginald: a smooth 3D body from blended shapes, with the bones that move each part, the fur's length and direction, and
his markings. Writes assets/cat.bin (read by src/cat.js).   pip install numpy scikit-image fast-simplification ; python3 tools/cat/sculpt.py

Space: x right, y up, z towards the viewer, feet at y = 0, about 5.9 tall with ears. The mouth is sculpted half open so that it can close.
"""
import numpy as np, json, os, sys
from skimage.measure import marching_cubes
import fast_simplification as fs
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'cat.bin'); H = .036 if '--fast' not in sys.argv else .08
V = lambda *a: np.array(a, float)
BONES = []; B = {}
def bone(n, parent, p): B[n] = len(BONES); BONES.append([n, B.get(parent, -1), list(map(float, p))])
bone('root', '', (0, 0, 0)); bone('hips', 'root', (0, 1.2, 0)); bone('chest', 'hips', (0, 1.95, 0)); bone('head', 'chest', (0, 2.78, .05)); bone('jaw', 'head', (0, 3.22, .35))
for i, s in enumerate((-1, 1)): bone(f'ear{i}', 'head', (s * 1.0, 4.72, .02))
for i, s in enumerate((-1, 1)): bone(f'arm{i}', 'chest', (s * .98, 2.36, .05)); bone(f'fore{i}', f'arm{i}', (s * 1.42, 1.78, .10)); bone(f'paw{i}', f'fore{i}', (s * 1.72, 1.18, .26))
for i, s in enumerate((-1, 1)): bone(f'leg{i}', 'hips', (s * .56, 1.0, .0)); bone(f'shin{i}', f'leg{i}', (s * .60, .60, .06)); bone(f'foot{i}', f'shin{i}', (s * .62, .26, .02))
TAIL = [V(0, .92, -.92), V(.12, .78, -1.36), V(.36, .86, -1.72), V(.60, 1.18, -1.92), V(.72, 1.58, -1.92), V(.68, 1.98, -1.80), V(.52, 2.32, -1.66), V(.34, 2.56, -1.56)]
for i in range(7): bone(f'tail{i}', 'hips' if not i else f'tail{i-1}', TAIL[i])
for i, s in enumerate((-1, 1)): bone(f'cheek{i}', 'head', (s * .72, 3.22, .75))
bone('belly', 'hips', (0, 1.42, .35))
# ---- shapes
def ell(p, c, r, rot=None):
    q = p - c
    if rot is not None: q = q @ rot
    r = np.asarray(r, float); k0 = np.linalg.norm(q / r, axis=-1); k1 = np.linalg.norm(q / (r * r), axis=-1); return np.where(k1 > 1e-9, k0 * (k0 - 1) / np.maximum(k1, 1e-9), -r.min())
def cap(p, a, b, ra, rb):
    ba = b - a; h = np.clip(((p - a) @ ba) / (ba @ ba), 0, 1); return np.linalg.norm(p - a - h[..., None] * ba, axis=-1) - (ra + (rb - ra) * h)
def rot(x=0, y=0, z=0):
    cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
smin = lambda a, b, k: np.minimum(a, b) - (lambda h: h * h * k * .25)(np.maximum(k - np.abs(a - b), 0) / k)
smax = lambda a, b, k: -smin(-a, -b, k)
EYE = [V(s * .69, 3.90, .93) for s in (-1, 1)]; ER = .55
def parts(p):                              # (distance, bone, how softly it joins what came before)
    L = [(ell(p, V(0, 1.42, .04), (1.24, .98, 1.06)), 'hips', .3), (ell(p, V(0, 1.42, .50), (.92, .82, .78)), 'belly', .35), (ell(p, V(0, 2.18, .0), (1.04, .86, .84)), 'chest', .45),
         (ell(p, V(0, 3.86, .06), (1.74, 1.30, 1.34)), 'head', .32), (ell(p, V(0, 4.25, .25), (1.38, .84, 1.08)), 'head', .35)]
    for i, s in enumerate((-1, 1)):
        L += [(ell(p, V(s * 1.12, 3.34, .42), (.78, .62, .72)), f'cheek{i}', .40), (ell(p, V(s * .30, 3.37, 1.25), (.43, .33, .37), rot(0, s * .25, 0)), 'head', .20), (ell(p, V(s * .72, 4.52, 1.02), (.60, .20, .30), rot(0, s * .5, -s * .10)), 'head', .28)]
        R_ = rot(-.10, 0, -s * .30); q = (p - V(s * 1.06, 4.98, .0)) @ R_          # an ear: a soft triangle, hollow at the front
        y = np.clip((q[..., 1] + .62) / 1.42, 0, 1); w = .58 * (1 - y) ** .82 + .06; ear = np.sqrt((q[..., 0] / w) ** 2 + (q[..., 2] / (.26 * (1 - y) + .07)) ** 2); d = (ear - 1) * np.minimum(w, .26 * (1 - y) + .07); d = np.maximum(d, np.maximum(-(q[..., 1] + .70), q[..., 1] - .84)); d = smax(d, -ell(q, V(0, -.06, .30), (.36, .62, .24)), .08); L.append((d, f'ear{i}', .20))
        a, f, w_ = V(s * .98, 2.36, .05), V(s * 1.42, 1.78, .10), V(s * 1.72, 1.18, .26); L += [(cap(p, a, f, .44, .37), f'arm{i}', .28), (cap(p, f, w_, .37, .31), f'fore{i}', .16)]
        pw = V(s * 1.84, .94, .36); L.append((ell(p, pw, (.37, .36, .40)), f'paw{i}', .14))
        for k, x in enumerate((-.21, 0, .21)): L.append((ell(p, pw + V(x, -.20, .24 - abs(x) * .3), (.145, .16, .18)), f'paw{i}', .07))
        L.append((ell(p, pw + V(-s * .30, .04, .22), (.13, .14, .16)), f'paw{i}', .10))
        L += [(cap(p, V(s * .56, 1.0, .0), V(s * .60, .56, .06), .55, .46), f'leg{i}', .28), (cap(p, V(s * .60, .58, .06), V(s * .62, .28, .04), .42, .32), f'shin{i}', .18), (ell(p, V(s * .66, .27, .34), (.40, .27, .60)), f'foot{i}', .14)]
        for k, x in enumerate((-.23, 0, .23)): L.append((ell(p, V(s * .66 + x, .25, .80 - abs(x) * .35), (.155, .19, .19)), f'foot{i}', .07))
    for i in range(7): L.append((cap(p, TAIL[i], TAIL[i + 1], .25 + .02 * np.sin(i), .25), f'tail{i}', .14 if i else .3))
    L.append((ell(p, V(0, 2.83, .98), (.50, .25, .52)), 'jaw', .16)); return L
MO = V(0, 3.06, 1.32); MR = (.45, .125, .74)          # the inside of the mouth
def field(p, full=False):
    L = parts(p); d = L[0][0]
    for e, _, k in L[1:]: d = smin(d, e, k)
    for c in EYE: d = smax(d, -(np.linalg.norm(p - c, axis=-1) - ER + .015), .05)
    d = smax(d, -cap(p, V(0, 3.50, 1.66), V(0, 3.17, 1.60), .030, .040), .035)      # the groove under his nose
    m = ell(p, MO, MR); d = smax(d, -m, .035); return (d, L, m) if full else d
lo, hi = V(-2.55, -.12, -2.45), V(2.55, 5.95, 1.95); n = np.ceil((hi - lo) / H).astype(int); g = np.empty(n, np.float32)
yy, zz = lo[1] + H * np.arange(n[1]), lo[2] + H * np.arange(n[2])
for i in range(n[0]): Y, Z = np.meshgrid(yy, zz, indexing='ij'); g[i] = field(np.stack([np.full_like(Y, lo[0] + H * i), Y, Z], -1))
v, f, *_ = marching_cubes(g, 0, spacing=(H,) * 3); v = v + lo; print('raw', len(v), len(f))
T = 26000
# keep the face fine: simplify the face gently and the rest harder
v = v.astype(np.float32); face = (v[:, 1] > 2.5) & (v[:, 2] > .55) & (v[:, 1] < 4.6); ff = face[f].all(1)
# the face keeps three times as many points as the rest
def part(keep, n):
    fi = f[keep]; u, inv = np.unique(fi, return_inverse=True); return fs.simplify(v[u], inv.reshape(-1, 3).astype(np.int32), target_count=n, agg=2)
fc = v[f].mean(1); isf = (fc[:, 1] > 2.55) & (fc[:, 1] < 4.7) & (fc[:, 2] > .55) & (np.abs(fc[:, 0]) < 1.45)
vo, fo = fs.simplify(v, f.astype(np.int32), target_count=T, agg=2); print('simple', len(vo), len(fo))
def grad(p, e=.004): return np.stack([field(p + V(*(e * (k == i) for k in range(3)))) - field(p - V(*(e * (k == i) for k in range(3)))) for i in range(3)], -1)
for _ in range(3):                                    # settle every point on the true surface
    d = field(vo.astype(float)); G = grad(vo.astype(float)); G /= np.linalg.norm(G, axis=1, keepdims=True) + 1e-9; vo = vo - np.clip(d, -.03, .03)[:, None] * G
P = vo.astype(float); d, L, m = field(P, True); N = grad(P); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
tri = P[fo]; fn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); flip = (fn * N[fo[:, 0]]).sum(1) < 0
if flip.mean() > .5: fo = fo[:, ::-1]
# ---- which bones move each point
W = np.zeros((len(P), len(BONES)))
SOFT = {'arm': 7, 'fore': 8, 'paw': 9, 'tail': 9, 'ear': 12, 'leg': 6, 'shin': 8, 'foot': 9, 'jaw': 11, 'cheek': 6, 'belly': 6}
D = np.stack([e for e, _, _ in L], 1); dm = D.min(1, keepdims=True); E = np.exp(-9 * np.maximum(D - dm, 0))
for k, (_, b, _) in enumerate(L): W[:, B[b]] = np.maximum(W[:, B[b]], E[:, k])
for b in range(7): W[:, B[f'tail{b}']] *= (P[:, 2] < -.6)                                    # the tail never pulls on his front
ins = np.clip((.06 - m) / .06, 0, 1) * (P[:, 2] > .5)                                      # the mouth: roof follows the head, floor follows the jaw
top = np.clip((P[:, 1] - 3.01) / .09, 0, 1); hd = W[:, B['head']].copy(); jw = W[:, B['jaw']].copy(); tot = hd + jw + 1e-6; corner = np.clip((np.abs(P[:, 0]) - .30) / .22, 0, 1); share = top * (1 - corner * .5) + corner * .25
W[:, B['head']] = hd * (1 - ins) + tot * share * ins; W[:, B['jaw']] = jw * (1 - ins) + tot * (1 - share) * ins
for s in (0, 1): W[:, B[f'cheek{s}']] *= .75 * (1 - ins)
up = P[:, 1] > 3.13; W[up, B['jaw']] *= np.clip(1 - (P[up, 1] - 3.13) / .25, 0, 1) * .6
W /= W.sum(1, keepdims=True); I4 = np.argsort(-W, 1)[:, :4]; W4 = np.take_along_axis(W, I4, 1); W4 /= W4.sum(1, keepdims=True)
# ---- markings, bare skin and fur
S = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((x - a) / (b - a), 0, 1))
x, y, z = P.T; ax = np.abs(x); cream = np.zeros(len(P))
muz = np.minimum(ell(P, V(-.30, 3.36, 1.24), (.50, .37, .46)), ell(P, V(.30, 3.36, 1.24), (.50, .37, .46))); cream = np.maximum(cream, S(.07, -.03, muz)); cream = np.maximum(cream, S(.10, -.02, ell(P, V(0, 2.84, 1.05), (.52, .30, .55))))
cream = np.maximum(cream, S(.10, -.06, ell(P, V(0, 1.72, .95), (.86, 1.05, .75)))); 
for s in (-1, 1): cream = np.maximum(cream, S(.10, -.02, ell(P, V(s * 1.86, .86, .42), (.44, .38, .5)))); cream = np.maximum(cream, S(.08, -.02, ell(P, V(s * .66, .20, .62), (.5, .34, .46))))
cream = np.maximum(cream, S(1.86, 2.14, y) * (np.min([np.linalg.norm(P - q, axis=1) for q in TAIL[4:]], 0) < .42))
bare = np.zeros(len(P)); 
for s in (-1, 1):
    q = (P - V(s * 1.06, 4.98, 0)) @ rot(-.10, 0, -s * .30); bare = np.maximum(bare, S(.05, -.02, ell(q, V(0, -.06, .26), (.34, .60, .46))) * (N[:, 2] > -.1) * (q[:, 2] > -.02))
    for c, r in [((s * 1.84, .78, .36), (.17, .14, .15))] + [((s * 1.84 + k, .60, .62 - abs(k) * .4), (.085, .10, .09)) for k in (-.21, 0, .21)] + [((s * .66, .02, .30), (.2, .1, .2))] + [((s * .66 + k, .10, .92 - abs(k) * .4), (.09, .10, .08)) for k in (-.23, 0, .23)]: bare = np.maximum(bare, S(.03, .0, ell(P, V(*c), r)))
inside = S(.05, .0, m) * (z > .4) * (z < 2) ; lip = S(.10, .03, m) * (z > .9)
eye = np.min([np.linalg.norm(P - c, axis=1) for c in EYE], 0) - ER
length = .25 + .10 * S(3.75, 3.2, y) * S(.75, 1.15, ax) * (y > 2.7) + .09 * S(2.9, 2.3, y) * S(.2, .8, z) * (y > 1.6) + .08 * (z < -1.0); face_ = (y > 2.75) & (z > .5) & (y < 4.7); length = np.where(face_, np.minimum(length, .15 + .26 * S(.75, 1.35, ax)), length)
length = np.where(muz < .06, .12, length); length *= S(.02, .22, eye) * .78 + .22; length = np.where(eye < .022, 0, length); phil = cap(P, V(0, 3.52, 1.66), V(0, 3.15, 1.60), .0, .0); length *= S(.05, .11, phil); ruff = S(1.75, 2.35, y) * S(2.95, 2.55, y) * S(.35, .85, z) * S(1.0, .6, ax); length += .22 * ruff; length += .10 * (z < -1.2) * (y > .8); paw = np.min([ell(P, V(s * 1.84, .94, .36), (.42, .45, .5)) for s in (-1, 1)] + [ell(P, V(s * .66, .27, .4), (.45, .35, .7)) for s in (-1, 1)], 0); length = np.where(paw < .08, .14, length); length = np.where(y > 4.75, .15, length); length += .16 * S(.22, .05, ax) * S(4.95, 5.12, y) * S(.9, .2, np.abs(z - .1))
length *= (1 - np.clip(bare * 1.4, 0, 1)) * (1 - np.clip(inside * 1.5 + lip * .55, 0, 1))
nose = V(0, 3.62, 1.6); c = P - nose; c[:, 1] -= .1; c /= np.linalg.norm(c, axis=1, keepdims=True) + 1e-6; down = np.tile(V(0, -1, .05), (len(P), 1)); wf = S(2.6, 3.0, y)[:, None]; comb = down * (1 - wf) + (c * .95 + V(0, -.32, -.25)) * wf
for s, i in ((-1, 0), (1, 1)): e = W[:, B[f'ear{i}']][:, None] > .5; comb = np.where(e, V(s * .15, 1, -.1), comb)
tl = z < -1.05
if tl.any():
    A_ = np.array(TAIL); k = np.argmin(np.linalg.norm(P[tl][:, None] - A_[None], axis=2), 1); t = A_[np.minimum(k + 1, 7)] - A_[np.maximum(k - 1, 0)]; comb[tl] = t / np.linalg.norm(t, axis=1, keepdims=True)
comb -= N * (comb * N).sum(1, keepdims=True); comb /= np.linalg.norm(comb, axis=1, keepdims=True) + 1e-6
u8 = lambda a: np.clip(np.round(a * 255), 0, 255).astype(np.uint8); i8 = lambda a: np.clip(np.round(a * 127), -127, 127).astype(np.int8)
pad = lambda a: np.concatenate([a, np.zeros((len(a), 1), a.dtype)], 1)
w8 = u8(W4); w8[:, 0] += (255 - w8.astype(int).sum(1)).astype(np.uint8)
ao = np.ones(len(P))
for h_ in (.10, .25, .5, .9): ao -= .30 * np.clip(1 - field(P + N * h_) / h_, 0, 1) * (.9 if h_ > .3 else .7)
ao = np.clip(ao, .12, 1)
# dark skin (eye rims, the line under the nose, lip edges), soft markings, blush
dark = np.clip(S(.045, .012, eye) + S(.060, .030, phil), 0, 1); stripe = np.zeros(len(P))
for a_, b_ in ((0, .10), (.30, .085), (-.30, .085)): stripe = np.maximum(stripe, S(b_, b_ * .4, np.abs(x - a_ * (1 + (y - 4.5) * .5))) * S(4.42, 4.62, y) * S(5.2, 5.0, y) * (z > .1))
for k_ in range(3): stripe = np.maximum(stripe, S(.075, .03, np.abs(y - (3.95 - k_ * .27) - (ax - 1.3) * .25)) * S(1.28, 1.5, ax) * (y > 2.9))
for k_ in range(4): stripe = np.maximum(stripe, S(.09, .04, np.abs(y - (2.1 - k_ * .36))) * S(-.35, -.7, z) * (ax < 1.2) * (z > -1.25)); stripe = np.maximum(stripe, S(.07, .03, np.abs(y - (2.0 - k_ * .24) + (ax - 1.4) * .4)) * S(1.05, 1.2, ax) * S(.25, .0, z) * (y > 1.15) * (y < 2.3))
blush = np.maximum(S(.42, .1, np.linalg.norm(P - V(1.05, 3.42, 1.05), axis=1)), S(.42, .1, np.linalg.norm(P - V(-1.05, 3.42, 1.05), axis=1)))
buf = [np.round(P * 5000).astype('<i2'), i8(N), i8(comb), np.stack([u8(cream), u8(bare), u8(length / .6), u8(np.clip(inside + 0, 0, 1))], 1), I4.astype(np.uint8), w8, np.stack([u8(dark), u8(stripe), u8(blush), u8(np.zeros(len(P)))], 1)]; names = ['p', 'n', 'c', 'm', 'si', 'sw', 'x']
# the rim of each eye: where the eyeball comes out of the face
def rim(c, s):
    a = V(s * .30, 0, 1); a /= np.linalg.norm(a); u = np.cross(V(0, 1, 0), a); u /= np.linalg.norm(u); w = np.cross(a, u); out = []
    for th in np.arange(72) / 72 * 2 * np.pi:
        ph = np.linspace(.2, 2.2, 240)[:, None]; q = c + (ER + .012) * (np.cos(ph) * a + np.sin(ph) * (np.cos(th) * u + np.sin(th) * w)); L_ = parts(q); d_ = L_[0][0]
        for e_, _, k_ in L_[1:]: d_ = smin(d_, e_, k_)
        i_ = np.argmax(d_ < .0) if (d_ < 0).any() else 239; out.append(q[i_])
    o = np.array(out)
    for _ in range(4): o = (np.roll(o, 1, 0) + 2 * o + np.roll(o, -1, 0)) / 4
    return np.round(o, 3).tolist()
# the nose: its own small sculpture
def nose(p):
    d = ell(p, V(0, 3.665, 1.60), (.215, .105, .125)); d = smin(d, ell(p, V(0, 3.56, 1.635), (.10, .10, .10)), .10)
    for s in (-1, 1): d = smin(d, ell(p, V(s * .13, 3.625, 1.60), (.10, .075, .10)), .06); d = smax(d, -ell(p, V(s * .105, 3.575, 1.715), (.055, .026, .07), rot(0, 0, s * .5)), .03)
    return smax(d, -cap(p, V(0, 3.62, 1.755), V(0, 3.46, 1.73), .010, .016), .025)
nl, nh, h_ = V(-.32, 3.36, 1.40), V(.32, 3.84, 1.84), .014; nn = np.ceil((nh - nl) / h_).astype(int); G_ = np.stack(np.meshgrid(*[nl[i] + h_ * np.arange(nn[i]) for i in range(3)], indexing='ij'), -1); nv, nf, *_ = marching_cubes(nose(G_), 0, spacing=(h_,) * 3); nv += nl; nv, nf = fs.simplify(nv.astype(np.float32), nf.astype(np.int32), target_count=2600, agg=2); nN = np.stack([nose(nv + V(*(.004 * (k == i) for k in range(3)))) - nose(nv - V(*(.004 * (k == i) for k in range(3)))) for i in range(3)], -1); nN /= np.linalg.norm(nN, axis=1, keepdims=True); tr = nv[nf]; nf = nf[:, ::-1] if ((np.cross(tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]) * nN[nf[:, 0]]).sum(1) < 0).mean() > .5 else nf
head = {'rim': [rim(EYE[0], -1), rim(EYE[1], 1)], 'nv': len(nv), 'nt': len(nf), 'v': len(P), 't': len(fo), 'bones': BONES, 'eye': [list(map(float, e)) for e in EYE], 'er': ER, 'at': {}}; body = b''
for nme, a in zip(names, buf):
    a = pad(a) if a.shape[1] == 3 else a; a[:, 3] = np.round(ao * 127) if nme == 'c' else a[:, 3]; head['at'][nme] = [len(body), a.dtype.str[1:], a.shape[1]]; body += a.tobytes(); body += b'\0' * (-len(body) % 4)
head['at']['i'] = [len(body), 'u2', 1]; body += fo.astype('<u2').tobytes(); body += b'\0' * (-len(body) % 4)
for k_, a_ in (('np', np.round(np.concatenate([nv, nv[:, :1] * 0], 1) * 5000).astype('<i2')), ('nn', pad(i8(nN))), ('ni', nf.astype('<u2'))): head['at'][k_] = [len(body), a_.dtype.str[1:], a_.shape[1]]; body += a_.tobytes(); body += b'\0' * (-len(body) % 4) 
hj = json.dumps(head, separators=(',', ':')).encode(); hj += b' ' * (-len(hj) % 4)
open(OUT, 'wb').write(np.array([len(hj)], '<u4').tobytes() + hj + body); print('wrote', OUT, os.path.getsize(OUT) // 1024, 'KB', len(P), 'points', len(fo), 'faces', len(BONES), 'bones')
