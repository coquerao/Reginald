// Perfect halves wake up. They grow eyes, look at each other and cheer. A small half complains instead.
{
  const L = [], eye = new T.MeshStandardMaterial({ color: '#ffffff', roughness: .25 }), pup = new T.MeshBasicMaterial({ color: '#1a0d18' }), lip = new T.MeshBasicMaterial({ color: '#7a1030' }), brow = new T.MeshBasicMaterial({ color: '#2a1024' }); let scene;
  const make = mad => { const g = new T.Group(), b = G.ball(18), e = []; for (const s of [-1, 1]) { const k = new T.Group(), w = new T.Mesh(b, eye), p = new T.Mesh(b, pup); w.scale.set(.15, .17, .1); p.scale.set(.075, .09, .05); p.position.z = .085; k.add(w, p); k.position.set(s * .17, .14, 0); g.add(k); e.push(p); if (mad) { const r = new T.Mesh(new T.BoxGeometry(.24, .05, .05), brow); r.position.set(s * .17, .33, .08); r.rotation.z = s * .45; g.add(r); } } const m = new T.Mesh(new T.TorusGeometry(.1, .032, 8, 18, Math.PI), lip); m.position.set(0, mad ? -.14 : -.04, .05); m.rotation.z = mad ? 0 : Math.PI; g.add(m); return { g, e }; };
  const add = (id, mad, to, sec) => { const o = G.food.slots.get(id); if (!o || L.length > 7 || L.some(q => q.id === id)) return; const f = make(mad); f.g.scale.setScalar(.01); scene.add(f.g); L.push({ ...f, id, o, t: 0, sec, mad, to }); o.sv += 5; };
  const near = (s, e, n) => s.list.filter(q => !q.whole && !q.spice && !q.dead && q.kind === (e.kind || q.kind) && Math.hypot(q.x - e.x, q.z - e.z) < 1.3).sort((a, b) => b.id - a.id).slice(0, n);
  const squeak = k => { const a = SQUEAKS[k], t = a[Math.random() * a.length | 0], v = typeof VOICE !== 'undefined' && VOICE[t]; if (v) A.load('say/' + v.f)?.then(() => A.play('say/' + v.f, { vol: .6 })); else A.play('mew', { vol: .3, rate: 2 }); return t; };
  G.buddies = {
    init(s) { scene = s; },
    twins(s, e) { const [a, b] = near(s, e, 2); if (!a || !b) return; add(a.id, 0, b, 1.7); add(b.id, 0, a, 1.7); if (Math.random() < .5) squeak('twins'); },
    jealous(s, e) { const L2 = near(s, e, 2).sort((a, b) => a.A - b.A); if (L2.length < 2) return; add(L2[0].id, 1, L2[1], 1.5); if (Math.random() < .35) squeak('jealous'); },
    clear() { for (const q of L) scene?.remove(q.g); L.length = 0; },
    frame(dt) { for (let i = L.length - 1; i >= 0; i--) { const f = L[i], o = G.food.slots.get(f.id); f.t += dt; if (!o || o !== f.o || f.t > f.sec) { scene.remove(f.g); L.splice(i, 1); if (!o && f.t < f.sec * .8 && Math.random() < .4) squeak('bye'); continue; } const q = o.q, k = Math.min(1, f.t * 7) * Math.min(1, (f.sec - f.t) * 6), x = o.x ?? q.x, z = o.z ?? q.z, s = Math.min(1.15, .55 + q.r * .75); f.g.position.set(x, (o.y ?? q.y) + .72 + Math.abs(Math.sin(f.t * 9)) * (f.mad ? .05 : .22) + (G.bob || 0), z + .22); f.g.quaternion.copy(G.cam.quaternion); f.g.rotateZ(Math.sin(f.t * (f.mad ? 30 : 9)) * (f.mad ? .05 : .14)); f.g.scale.setScalar(Math.max(.01, back(clamp(k)) * s)); const dx = clamp((f.to.x - x) * .6, -1, 1) * .05; for (const e of f.e) { e.position.x = dx; e.position.y = Math.sin(f.t * 5) * .015; } } }
  };
}
