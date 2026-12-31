"""Films the demo video from the real game, frame by frame on its own clock, with the game's own sound.

    python3 -m http.server 8125 &          (in the repository's root, after tools/build.py)
    python3 tools/make_trailer.py          -> media/reginald-demo.mp4 (1080x1920, 30 frames a second)
    python3 tools/make_trailer.py --quick  -> small and rough, to check the timing

How it works: the page's clock, timers, CSS animations and sound are all driven from here, so a slow computer
gives the same smooth film. The sound is rendered by the browser's own OfflineAudioContext at the end.
"""
import asyncio, base64, os, subprocess, sys
from playwright.async_api import async_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); QUICK = '--quick' in sys.argv
FPS = 6 if QUICK else 24; W, H = 432, 768; DPR = 1 if QUICK else 1.5; TMP = '/tmp/trailer'; os.makedirs(TMP, exist_ok=True); LEN = 60
CLOCK = r'''
window.__hold = 1; window.VT = 0; const RT = window.setTimeout.bind(window); window.nap = ms => new Promise(r => RT(r, ms)); let live = false, ids = 1e6; const Q = [];
window.setTimeout = (f, ms = 0, ...a) => { if (!live) return RT(f, ms, ...a); Q.push({ t: VT + ms / 1000, f: () => f(...a), id: ++ids }); return ids; }; const CT = window.clearTimeout.bind(window); window.clearTimeout = i => { const k = Q.findIndex(q => q.id === i); k >= 0 ? Q.splice(k, 1) : CT(i); };
let sd = 20261231; Math.random = () => { sd = (sd + 0x6D2B79F5) | 0; let t = Math.imul(sd ^ sd >>> 15, 1 | sd); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const Off = window.OfflineAudioContext; window.AudioContext = window.webkitAudioContext = function () {
  const C = new Off(2, 44100 * __LEN__, 44100); Object.defineProperty(C, 'currentTime', { get: () => VT }); Object.defineProperty(C, 'state', { get: () => 'running' }); C.resume = C.suspend = () => Promise.resolve();
  const mk = C.createBufferSource.bind(C); C.createBufferSource = () => { const s = mk(), go = s.start.bind(s), no = s.stop.bind(s); let on = false; s.start = (t = 0, ...a) => { on = true; go(Math.max(t, VT), ...a); }; s.stop = (t = 0) => { if (on) no(Math.max(t, VT)); }; return s; }; window.OCTX = C; return C; };
const seen = new Map(); window.rewind = d => { VT -= d; for (const q of Q) q.t -= d; for (const [a, t] of seen) seen.set(a, t - d); };
window.tickAll = (dt, blind) => { live = true; const n = Math.max(1, Math.round(dt * 60)); for (let i = 0; i < n; i++) { VT += dt / n; for (;;) { const k = Q.findIndex(q => q.t <= VT); if (k < 0) break; Q.splice(k, 1)[0].f(); } window.onstep?.(); G.dev.frame(dt / n); }
  for (const a of document.getAnimations()) { if (!seen.has(a)) { a.pause(); seen.set(a, VT); } const e = a.effect.getComputedTiming().endTime, t = (VT - seen.get(a)) * 1000; if (t >= e) { try { a.finish(); } catch { } } else a.currentTime = t; } if (!blind) G.dev.draw(); };
'''.replace('__LEN__', str(LEN))
CAP = r'''
{ const s = document.createElement('style'); s.textContent = `#cap{position:absolute;left:0;right:0;z-index:90;text-align:center;font:400 40px/1.04 "Lilita One",sans-serif;color:#fff;-webkit-text-stroke:9px #3a0a26;paint-order:stroke fill;pointer-events:none;padding:0 18px;bottom:104px;text-wrap:balance}#cap.top{bottom:auto;top:22px}#cap b{color:#ffd34d;font-weight:400}#fin{position:absolute;inset:0;z-index:89;display:none;background:linear-gradient(#0000 38%,#3a0a26ee 74%,#3a0a26);}#fin.on{display:block}#fin h1{position:absolute;left:0;right:0;bottom:196px;margin:0;text-align:center;font:400 56px/1 "Lilita One";color:#fff;-webkit-text-stroke:10px #3a0a26;paint-order:stroke fill}#fin h1 span{display:block;font-size:66px;color:#ffd34d}#fin p{position:absolute;left:0;right:0;bottom:96px;text-align:center;font:800 24px Nunito,sans-serif;color:#fff;margin:0}.film #coach,.film #pause,.film #sound,.film #thumb,.film .mis,.film .acts,.film #wake small{visibility:hidden!important}`; document.head.append(s); document.body.classList.add('film');
  const c = document.createElement('div'); c.id = 'cap'; const f = document.createElement('div'); f.id = 'fin'; f.innerHTML = '<h1><span>Sir Reginald</span>Is Not Impressed</h1><p>60 levels. One very fussy cat.<br>coquerao.github.io/Reginald</p>'; document.querySelector('#stage').append(f, c); let t0 = -9;
  window.cap = (h, top) => { c.innerHTML = h; c.className = top ? 'top' : ''; if (h) c.animate([{ transform: 'scale(.6)', opacity: 0 }, { transform: 'scale(1.08)', opacity: 1, offset: .6 }, { transform: 'scale(1)', opacity: 1 }], { duration: 260, easing: 'ease-out' }); };
  window.fin = () => { cap(''); f.classList.add('on'); f.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 350 }); };
  // the best of many tries, played on a copy of the table
  window.bestThrow = (want, n = 70) => { const K = Kitchen, j = K.dump(G.dev.S); let top = -1, out = [0, 1]; for (let i = 0; i < n; i++) { let a = (i / (n - 1) * 2 - 1) * 1.1, p = [1, .8][i % 2], s = K.load(j); a = K.snap(s, a, .06); if (!K.launch(s, a, p)) continue; let c = 0, k = 0, perf = 0, first = 99, sw = 0; while (k++ < 60 * 7) { if (K.reach(s) && K.eta(s) < .06) { K.swat(s, 1); sw++; } const go = K.step(s); for (const e of s.ev) { if (e.k === 'cut' || e.k === 'pop') c++; if (e.k === 'perfect') { perf++; first = Math.min(first, k / 60); } } s.ev.length = 0; if (!go) break; } const v = want({ c, perf, first, sw, sec: k / 60 }); if (v > top) { top = v; out = [a, p, { c, perf, first, sw, sec: k / 60 }]; } } return out; };
  window.auto = () => { window.onstep = () => { if (G.dev.mode === 'fly') { const S = G.dev.S; if (Kitchen.reach(S) && Kitchen.eta(S) !== null && Kitchen.eta(S) < .07) G.dev.spin(); } }; }; }
'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--autoplay-policy=no-user-gesture-required'])
        c = await b.new_context(viewport={'width': W, 'height': H}, device_scale_factor=DPR); pg = await c.new_page(); n = [0]; pg.on('pageerror', lambda e: print('ERR', e))
        await pg.add_init_script(CLOCK); await pg.goto('http://localhost:8125/index.html'); await pg.wait_for_function("document.querySelector('#loading').hidden", timeout=120000)
        js = pg.evaluate; await js(CAP + 'auto(); G.lite = 0; G.rig.density(.72); A.wake()')
        await js("(async()=>{ await Promise.all('" + ' '.join(sorted(f[:-4] for f in os.listdir(ROOT + '/assets/sound') if f.endswith('.mp3'))) + "'.split(' ').map(A.load)); for (const k in VOICE) await A.load('say/' + VOICE[k].f); await document.fonts.load('40px \"Lilita One\"'); })()")
        async def roll(sec, until=None):
            for _ in range(int(sec * FPS + .5)):
                await js(f'tickAll({1 / FPS})'); await js('nap(1)'); await pg.screenshot(path=f'{TMP}/f{n[0]:05d}.jpg', type='jpeg', quality=93); n[0] += 1
                if until and await js(until): return
        async def off(sec, until='false'):                                   # time that passes without being filmed (no sound either)
            await js(f"(async()=>{{ const v=VT; A.hush=1; for(let i=0;i<{int(sec*30)};i++){{ tickAll(1/30,1); if(i%6==0) await nap(2); if({until}) break; }} rewind(VT-v); A.hush=0; }})()")
        mark = lambda s: print(f'{n[0] / FPS:5.1f}s {s}', flush=True)
        shots = {}
        async def keep(name): shots[name] = n[0]
        exec(compile(open(ROOT + '/tools/trailer_script.py').read(), 'trailer_script.py', 'exec'), g := {'js': js, 'roll': roll, 'off': off, 'mark': mark, 'pg': pg, 'asyncio': asyncio}); await g['film']()
        T = n[0] / FPS; mark('end'); wav = await js("(async()=>{ delete OCTX.state; const r = await Object.getPrototypeOf(OCTX).startRendering?.call(OCTX) ?? await OCTX.startRendering(); const N = Math.floor(" + str(T) + "*44100), o = new Int16Array(N*2), l = r.getChannelData(0), q = r.getChannelData(1); for (let i = 0; i < N; i++) { const f = Math.min(1, (N - i) / 44100); o[i*2] = Math.max(-1, Math.min(1, l[i] * f)) * 32767; o[i*2+1] = Math.max(-1, Math.min(1, q[i] * f)) * 32767; } const u = new Uint8Array(o.buffer); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode(...u.subarray(i, i + 32768)); return btoa(s); })()")
        open(TMP + '/a.raw', 'wb').write(base64.b64decode(wav)); await b.close()
    out = ROOT + '/media/reginald-demo.mp4' if not QUICK else '/tmp/quick.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-start_number', '0', '-i', TMP + '/f%05d.jpg', '-f', 's16le', '-ar', '44100', '-ac', '2', '-i', TMP + '/a.raw', '-frames:v', str(n[0]), '-vf', 'scale=1080:1920:flags=lanczos,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-b:v', '4500k', '-maxrate', '6500k', '-bufsize', '9000k', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', out], check=True); print(out)
asyncio.run(main())
