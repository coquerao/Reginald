// Engine: storage, sound, renderer, light, particles, timing.
const T = THREE, $ = s => document.querySelector(s), clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), mix = (a, b, t) => a + (b - a) * t, rand = (a = 1, b = 0) => b + Math.random() * (a - b), ease = t => 1 - (1 - t) ** 3;
const back = t => 1 + 2.7 * (t - 1) ** 3 + 1.7 * (t - 1) ** 2, v3 = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z), calm = matchMedia('(prefers-reduced-motion:reduce)').matches, fmt = n => Math.round(n).toLocaleString('en-US');
const G = { games: {}, now: null, time: 0 };

/* ---------- saved progress (this browser only) ---------- */
G.save = (() => { const base = { best: 0, bestThrow: 0, bestCombo: 0, course: 0, runs: 0, wins: 0, cuts: 0, pops: 0, cleans: 0, feats: {}, seen: {}, daily: {}, sound: true, t1: 0, t2: 0, t3: 0, days: 0, last: null, perfs: 0, wheel: 'classic', wheels: {}, rep: 0, repmax: 0, run: null, hist: [], obs: {}, told: 0, t4: 0, recipes: {}, heads: {}, steady: false, coins: 60, look: { fur: 'blue', pat: 'plain', iris: 'amber', hat: 'none', eyes: 'monocle', face: 'none', neck: 'bow', body: 'none', back: 'none', feet: 'none', hold: 'none' }, shape: {}, own: {}, tour: {}, sym: 0 }; let d = {}; try { d = JSON.parse(localStorage.getItem('reginald-1')) || {}; } catch { } d = { ...base, ...d }; d.look = { ...base.look, ...d.look }; d.put = () => { try { const { put, ...o } = d; localStorage.setItem('reginald-1', JSON.stringify(o)); } catch { } }; return d; })();
G.today = () => { const d = new Date(); return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate(); };

/* ---------- sound ---------- */
const A = G.audio = {
  ctx: null, buf: {}, layers: {}, t0: 0, bpm: 120, on: G.save.sound,
  LEN: { m_base: 32, m_mid: 32, m_hot: 32 },
  wake() {
    if (!A.ctx) {
      try { if (navigator.audioSession) navigator.audioSession.type = 'playback'; } catch { }
      const C = A.ctx = new (window.AudioContext || window.webkitAudioContext)(); const comp = C.createDynamicsCompressor(); comp.threshold.value = -14; comp.ratio.value = 5; comp.connect(C.destination);
      A.master = C.createGain(); A.master.gain.value = A.on ? 1 : 0; A.master.connect(comp); A.mus = C.createGain(); A.mus.gain.value = .5; A.filt = C.createBiquadFilter(); A.filt.type = 'lowpass'; A.filt.frequency.value = 19000; A.mus.connect(A.filt); A.filt.connect(A.master); A.sfx = C.createGain(); A.sfx.connect(A.master);
    }
    if (A.ctx.state !== 'running' && !document.hidden) A.ctx.resume(); return A.ctx;
  },
  load(n) { if (A.buf[n] instanceof AudioBuffer) return Promise.resolve(A.buf[n]); return A.buf[n] ??= fetch(`assets/sound/${n}.mp3`).then(r => { if (!r.ok) throw 0; return r.arrayBuffer(); }).then(b => new Promise((ok, no) => A.wake().decodeAudioData(b, ok, no))).then(b => A.buf[n] = b).catch(() => { delete A.buf[n]; }); },
  play(n, { vol = .8, rate = 1, at = 0, pan = 0 } = {}) {
    if (!A.ctx || A.hush) return; const b = A.buf[n]; if (!(b instanceof AudioBuffer)) { A.load(n); return; } const s = A.ctx.createBufferSource(), g = A.ctx.createGain(); s.buffer = b; s.playbackRate.value = rate; g.gain.value = vol; s.connect(g);
    if (pan && A.ctx.createStereoPanner) { const p = A.ctx.createStereoPanner(); p.pan.value = pan; g.connect(p).connect(A.sfx); } else g.connect(A.sfx); s.start(at ? Math.max(at, A.ctx.currentTime) : 0); return s;
  },
  note(n, semi, o = {}) { A.play(n, { ...o, rate: 2 ** (semi / 12) }); },
  async music(names, bpm) {                                         // start every layer at the same moment so that they stay in step
    const tok = A.tok = {}; A.stop(); await Promise.all(names.map(A.load)); if (A.tok !== tok || !A.ctx) return; const C = A.ctx, t = C.currentTime + .08; A.t0 = t; A.bpm = bpm; A.layers = {};
    names.forEach((n, i) => { const b = A.buf[n]; if (!(b instanceof AudioBuffer)) return; const s = C.createBufferSource(), g = C.createGain(); s.buffer = b; s.loop = true; s.loopStart = .2; s.loopEnd = .2 + A.LEN[n]; g.gain.value = 0; s.connect(g).connect(A.mus); s.start(t, .2); A.layers[n] = { s, g, v: 0 }; if (!i) A.level(n, 1, .4); });
  },
  async place(n) {                                                   // one extra layer for the place we are in, in step with the rest
    if (A.spot === n) return; const old = A.layers[A.spot]; if (old) { const o = A.spot; old.g.gain.setTargetAtTime(0, A.ctx.currentTime, .3); old.s.stop(A.ctx.currentTime + 1.5); delete A.layers[o]; } A.spot = n; if (!n || n === 'p_shop' || !A.ctx) return; await A.load(n); while (A.spot === n && !A.layers.m_base) await new Promise(r => setTimeout(r, 200)); const b = A.buf[n], C = A.ctx; if (A.spot !== n || A.layers[n] || !(b instanceof AudioBuffer)) return; const s = C.createBufferSource(), g = C.createGain(), t = C.currentTime + .05; s.buffer = b; s.loop = true; s.loopStart = .2; s.loopEnd = 32.2; g.gain.value = 0; s.connect(g).connect(A.mus); s.start(t, .2 + (((t - A.t0) % 32) + 32) % 32); A.layers[n] = { s, g, v: 0 }; A.level(n, .8, 1);
  },
  level(n, v, sec = .8) { const l = A.layers[n]; if (l && l.v !== v) { l.v = v; l.g.gain.setTargetAtTime(v, A.ctx.currentTime, sec / 3); } },
  duck(v = .25, sec = 1.2) { if (!A.ctx) return; const g = A.mus.gain, t = A.ctx.currentTime; g.cancelScheduledValues(t); g.setTargetAtTime(.5 * v, t, .04); g.setTargetAtTime(.5, t + sec, .35); },
  muffle(on) { A.filt?.frequency.setTargetAtTime(on ? 620 : 19000, A.ctx.currentTime, .18); },
  stop() { for (const k in A.layers) { const l = A.layers[k]; l.g.gain.setTargetAtTime(0, A.ctx.currentTime, .08); l.s.stop(A.ctx.currentTime + .5); } A.layers = {}; },
  beat() { return A.ctx && Object.keys(A.layers).length ? Math.max(0, (A.ctx.currentTime - A.t0) * A.bpm / 60) : G.time * A.bpm / 60; },
  when(b) { return A.t0 + b * 60 / A.bpm; },
  toggle() { A.on = G.save.sound = !A.on; G.save.put(); A.wake(); A.master.gain.setTargetAtTime(A.on ? 1 : 0, A.ctx.currentTime, .03); }
};
document.addEventListener('visibilitychange', () => { if (A.ctx) document.hidden ? A.ctx.suspend() : A.ctx.resume(); });
addEventListener('pointerdown', () => A.ctx && A.wake(), true);
G.buzz = p => { try { navigator.vibrate?.(p); } catch { } };

/* ---------- drawing ---------- */
const cv = $('#view'), R = G.renderer = new T.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'high-performance' });
R.outputColorSpace = T.SRGBColorSpace; R.toneMapping = T.ACESFilmicToneMapping; R.shadowMap.enabled = true; R.shadowMap.type = T.PCFSoftShadowMap;
let dpr = Math.min(2, devicePixelRatio || 1), W = 1, H = 1;
G.size = () => { H = innerHeight; W = Math.min(innerWidth, Math.round(H * 1.0)); const st = $('#stage'); st.style.width = W + 'px'; R.setPixelRatio(dpr); R.setSize(W, H, false); G.fit?.(W, H); };
addEventListener('resize', G.size);
const envs = {}; G.env = n => envs[n] ??= new Promise(ok => { const im = new Image(); im.onload = () => {
  const c = document.createElement('canvas'); c.width = im.width; c.height = im.height; const x = c.getContext('2d', { willReadFrequently: true }); x.drawImage(im, 0, 0); const d = x.getImageData(0, 0, c.width, c.height).data, f = new Uint16Array(d.length); for (let y = 0; y < c.height; y++) for (let i = 0; i < c.width; i++) { const p = (y * c.width + i) * 4, q = ((c.height - 1 - y) * c.width + i) * 4; for (let k = 0; k < 3; k++) f[q + k] = T.DataUtils.toHalfFloat((2 ** (d[p + k] / 255 * 9) - 1) / 8); f[q + 3] = 15360; }
  const t = new T.DataTexture(f, c.width, c.height, T.RGBAFormat, T.HalfFloatType); t.mapping = T.EquirectangularReflectionMapping; t.magFilter = t.minFilter = T.LinearFilter; t.needsUpdate = true; const P = new T.PMREMGenerator(R), e = P.fromEquirectangular(t).texture; t.dispose(); ok(e); }; im.onerror = () => ok(null); im.src = `assets/img/${n}.png`; });
G.tex = (w, h, draw, o = {}) => { const c = document.createElement('canvas'); c.width = w; c.height = h; draw(c.getContext('2d'), w, h); const t = new T.CanvasTexture(c); t.anisotropy = 4; if (!o.data) t.colorSpace = T.SRGBColorSpace; if (o.rep) { t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(o.rep, o.rep); } return t; };
G.rbox = (x, y, z, r, s = 5) => { const g = new T.BoxGeometry(x, y, z, s * 2, s * 2, s * 2), p = g.attributes.position, n = g.attributes.normal, h = [x / 2 - r, y / 2 - r, z / 2 - r], a = v3(), b = v3();
  const warp = (v, half, full) => { const t = v / full; return Math.sign(t) * (Math.abs(t) > .72 ? half + (Math.abs(t) - .72) / .28 * r : Math.abs(t) / .72 * half); };
  for (let i = 0; i < p.count; i++) { a.set(warp(p.getX(i), h[0], x / 2), warp(p.getY(i), h[1], y / 2), warp(p.getZ(i), h[2], z / 2)); b.set(clamp(a.x, -h[0], h[0]), clamp(a.y, -h[1], h[1]), clamp(a.z, -h[2], h[2])); const d = a.clone().sub(b); if (d.lengthSq() < 1e-9) d.set(n.getX(i), n.getY(i), n.getZ(i)); d.normalize(); p.setXYZ(i, b.x + d.x * r, b.y + d.y * r, b.z + d.z * r); n.setXYZ(i, d.x, d.y, d.z); } return g; };
G.merge = parts => { const P = [], Nn = [], C = [], I = []; let o = 0; for (const { g, c, p = [0,0,0], r = [0,0,0], s = [1,1,1] } of parts) { const m = new T.Matrix4().compose(v3(...p), new T.Quaternion().setFromEuler(new T.Euler(...r)), v3(...(typeof s === 'number' ? [s,s,s] : s))), h = g.clone().applyMatrix4(m), q = new T.Color(c), a = h.attributes.position, b = h.attributes.normal; for (let i = 0; i < a.count; i++) { P.push(a.getX(i), a.getY(i), a.getZ(i)); Nn.push(b.getX(i), b.getY(i), b.getZ(i)); C.push(q.r, q.g, q.b); } if (h.index) for (const i of h.index.array) I.push(i + o); else for (let i = 0; i < a.count; i++) I.push(i + o); o += a.count; } const g = new T.BufferGeometry(); g.setAttribute('position', new T.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new T.Float32BufferAttribute(Nn, 3)); g.setAttribute('color', new T.Float32BufferAttribute(C, 3)); g.setIndex(I); return g; };
G.ball = (n = 20) => new T.SphereGeometry(1, n, Math.round(n * .7));
G.sky = (top, mid, bot) => { const m = new T.ShaderMaterial({ side: T.BackSide, depthWrite: false, fog: false, uniforms: { a: { value: new T.Color(top) }, b: { value: new T.Color(mid) }, c: { value: new T.Color(bot) }, t: { value: 0 }, aur: { value: 0 } },
  vertexShader: 'varying vec3 d;void main(){d=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader: `varying vec3 d;uniform vec3 a,b,c;uniform float t,aur;
  float h(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
  void main(){vec3 q=normalize(d);float y=q.y;vec3 k=mix(b,a,smoothstep(.0,.75,y));k=mix(k,c,smoothstep(.02,-.6,y));
  if(aur>0.){vec2 s=vec2(atan(q.x,-q.z),y);float st=0.;for(int i=0;i<2;i++){vec2 g=s*vec2(26.,30.)*(1.+float(i)*.9);vec2 id=floor(g);vec2 f=fract(g)-.5;vec2 o=(vec2(h(id),h(id+7.3))-.5)*.7;float w=h(id+3.1);st+=smoothstep(.09*w,.0,length(f-o))*step(.62,w)*(.55+.45*sin(t*2.+w*40.));}k+=st*vec3(.85,.93,1.);
   for(int i=0;i<3;i++){float fi=float(i);float x=s.x*(1.2+fi*.5)+fi*2.+t*.03;float c0=.17+.15*fi+.13*n(vec2(x*1.4,t*.06+fi))+.05*sin(x*2.3+t*.15);float ray=.3+.7*n(vec2(s.x*34.+fi*9.,t*.35));float e=y-c0;float v=smoothstep(0.,.07,e)*exp(-max(e,0.)*8.)*ray*(.12+.88*n(vec2(x*1.6+4.,t*.05)))*.62;k+=v*mix(vec3(.10,1.,.55),vec3(.55,.25,1.),clamp(e*3.2,0.,1.))*aur*(1.-fi*.22);}}
  gl_FragColor=vec4(k,1.);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
  }` }); const s = new T.Mesh(new T.SphereGeometry(60, 40, 24), m); s.frustumCulled = false; s.renderOrder = -10; return s; };
const glowTex = G.tex(64, 64, (x) => { const g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, '#fff'); g.addColorStop(.25, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); });
const starTex = G.tex(64, 64, x => { x.fillStyle = '#fff'; x.beginPath(); for (let i = 0; i < 10; i++) { const a = -Math.PI / 2 + i * Math.PI / 5, r = i % 2 ? 13 : 30; x.lineTo(32 + r * Math.cos(a), 32 + r * Math.sin(a)); } x.closePath(); x.lineJoin = 'round'; x.lineWidth = 3; x.strokeStyle = '#fff'; x.stroke(); x.fill(); });
const dropTex = G.tex(64, 64, x => { const g = x.createRadialGradient(25, 23, 2, 32, 32, 30); g.addColorStop(0, '#fff'); g.addColorStop(.22, '#e6e6e6'); g.addColorStop(.75, '#bdbdbd'); g.addColorStop(1, '#8a8a8a'); x.fillStyle = g; x.beginPath(); x.arc(32, 32, 29, 0, 7); x.fill(); });
G.glow = (c, s = 1, o = 1) => { const m = new T.Sprite(new T.SpriteMaterial({ map: glowTex, color: c, transparent: true, opacity: o, blending: T.AdditiveBlending, depthWrite: false })); m.scale.setScalar(s); return m; };
G.particles = (scene, max = 500) => {                                // one pool per game
  const S = []; for (let i = 0; i < 3; i++) { const g = new T.BufferGeometry(), p = new Float32Array(max * 3), c = new Float32Array(max * 3), z = new Float32Array(max); g.setAttribute('position', new T.BufferAttribute(p, 3)); g.setAttribute('color', new T.BufferAttribute(c, 3)); g.setAttribute('size', new T.BufferAttribute(z, 1));
    const m = new T.ShaderMaterial({ transparent: true, depthWrite: false, blending: i ? T.NormalBlending : T.AdditiveBlending, uniforms: { map: { value: [glowTex, starTex, dropTex][i] }, k: { value: 1 } }, vertexShader: 'attribute float size;attribute vec3 color;varying vec3 c;uniform float k;void main(){c=color;vec4 p=modelViewMatrix*vec4(position,1.);gl_PointSize=size*k/-p.z;gl_Position=projectionMatrix*p;}', fragmentShader: 'uniform sampler2D map;varying vec3 c;void main(){vec4 t=texture2D(map,gl_PointCoord);if(t.a<.02)discard;gl_FragColor=vec4(c*t.rgb,t.a);\n#include <colorspace_fragment>\n}' });
    const o = new T.Points(g, m); o.frustumCulled = false; o.keep = true; scene.add(o); S.push({ o, p, c, z, L: Array.from({ length: max }, () => ({ l: 0 })), i: 0 }); }
  const col = new T.Color();
  return { emit(kind, n, pos, { color = '#fff', speed = 2, up = 0, size = .3, life = .9, grav = -3, spread = 1, dir = null } = {}) { const s = S[kind === 'star' ? 1 : kind === 'drop' ? 2 : 0]; if (calm) n = Math.ceil(n / 3); for (let k = 0; k < n; k++) { const q = s.L[s.i = (s.i + 1) % max]; const a = v3(rand(1, -1), rand(1, -1), rand(1, -1)).normalize().multiplyScalar(speed * rand(1, .35) * spread); if (dir) a.addScaledVector(dir, speed); a.y += up; q.l = q.L = life * rand(1.2, .6); q.v = a; q.g = grav; q.s = size * rand(1.3, .5); q.c = col.set(Array.isArray(color) ? color[Math.random() * color.length | 0] : color).clone(); s.p[s.i * 3] = pos.x; s.p[s.i * 3 + 1] = pos.y; s.p[s.i * 3 + 2] = pos.z; } },
    step(dt, cam) { for (const s of S) { s.o.material.uniforms.k.value = H * dpr / (2 * Math.tan(cam.fov * Math.PI / 360)); s.L.forEach((q, i) => { if (q.l <= 0) { if (s.z[i]) s.z[i] = 0; return; } q.l -= dt; q.v.y += q.g * dt; q.v.multiplyScalar(1 - dt * 1.4); s.p[i*3] += q.v.x * dt; s.p[i*3+1] += q.v.y * dt; s.p[i*3+2] += q.v.z * dt; const t = clamp(q.l / q.L); s.z[i] = q.s * Math.min(1, t * 2.2); s.c[i*3] = q.c.r * t; s.c[i*3+1] = q.c.g * t; s.c[i*3+2] = q.c.b * t; if (s !== S[0]) { s.c[i*3] = q.c.r; s.c[i*3+1] = q.c.g; s.c[i*3+2] = q.c.b; } }); s.o.geometry.attributes.position.needsUpdate = s.o.geometry.attributes.color.needsUpdate = s.o.geometry.attributes.size.needsUpdate = true; } } };
};
G.tweens = []; G.tween = (sec, fn, done, delay = 0) => { const t = { t: -delay, sec, fn, done }; G.tweens.push(t); return t; }; G.wait = (sec, fn) => G.tween(.001, () => { }, fn, sec);
G.shake = 0;
const conf = (() => { const c = $('#confetti'), x = c.getContext('2d'); let P = [], run = 0; const step = () => { x.clearRect(0, 0, c.width, c.height); P = P.filter(p => p.y < c.height + 30); for (const p of P) { p.vy += .13; p.vx *= .99; p.vy *= .985; p.x += p.vx; p.y += p.vy; p.a += p.va; x.save(); x.translate(p.x, p.y); x.rotate(p.a); x.scale(1, Math.cos(p.a * 2.3)); x.fillStyle = p.c; if (p.r) { x.beginPath(); x.arc(0, 0, p.s * .5, 0, 7); x.fill(); } else x.fillRect(-p.s / 2, -p.s / 3, p.s, p.s * .66); x.restore(); } run = P.length ? requestAnimationFrame(step) : 0; };
  return (n = 120, col = ['#ff5a4e', '#ffc22e', '#2ec4d6', '#fff', '#a884ff', '#5fd08a']) => { if (calm) return; c.width = W; c.height = H; for (let i = 0; i < n; i++) P.push({ x: W / 2 + rand(60, -60), y: H * .42, vx: rand(9, -9), vy: rand(-4, -13), a: rand(6), va: rand(.25, -.25), s: rand(13, 6), c: col[i % col.length], r: i % 3 === 0 }); if (!run) step(); }; })();
G.confetti = conf;
