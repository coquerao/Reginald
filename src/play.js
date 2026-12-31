// Reginald plays with whoever is holding the phone, while they are at the table: he can be tapped and stroked, he comments
// on their aim, and he gets up to things while they think. Nothing here touches the rules: the desserts only wobble.
{
  const pick = a => a[Math.random() * a.length | 0], cool = {}, ready = (k, sec) => { if ((cool[k] || 0) > G.time) return false; cool[k] = G.time + sec; return true; };
  const TRICKS = ['splat', 'knock', 'nudge', 'boo', 'stare', 'drum', 'groom', 'sulk', 'flex'];
  let say = () => { }, spotOf = null, hits = 0, since = 0, down = null, bag = [], wait = 5.5, trick = '', aimT = 0, wasLined = 0, wasPow = 0, atHim = 0, ko = 0, strokes = 0, angry = 0;
  const C = G.cat, tell = (L, sec = 2.4) => say(pick(L), sec);
  const P = G.play = {
    init(o) { say = o.say; spotOf = o.at; },
    get trick() { return trick; }, get hits() { return hits; },
    reset() { hits = since = aimT = atHim = strokes = angry = wasLined = wasPow = 0; wait = 5.5; down = null; if (ko || trick) { C.stop(); C.stars(0); } ko = 0; trick = ''; C.eyeOn(null); },
    on(x, y) { const c = spotOf(C.face()), k = H * .085; return Math.abs(x - c.x) < k * 1.25 && y > c.y - k * 1.25 && y < c.y + k * 1.7 ? [clamp((x - c.x) / k, -1.2, 1.2), clamp((c.y - y) / k, -1.4, 1.2)] : null; },
    // a finger lands on him: he feels it straight away
    down(x, y) {
      const h = P.on(x, y); down = { x, y, t: 0, h: !!h, pet: 0 }; if (trick) { const was = trick; trick = ''; C.stop(); if (was === 'stare' && h) tell(LINES.starewin); } if (!h) return false;
      hits = since > 0 ? hits + 1 : 1; since = 1.15; C.hit(h[0], h[1], ko ? .4 : Math.min(1.7, .55 + hits * .11)); const p = C.face(); G.fxp.emit(hits > 2 ? 'star' : 'glow', hits > 2 ? 7 : 4, p, { color: hits > 5 ? ['#ff5a4e', '#ffd84a', '#fff'] : ['#fff', '#ffe27a'], speed: 3.4, up: 1.2, size: hits > 2 ? .45 : .35, life: .45, grav: -3 });
      A.play(hits > 2 ? 'bump' : 'tap', { vol: .55, rate: Math.min(1.9, 1.05 + hits * .055) }); G.buzz(hits > 4 ? 18 : 8); if (ko) return true;
      if (hits === 3) { C.mood('shock', .5); tell(STAGE.hit1); } else if (hits === 7) { angry = 1; C.mood('mad', 3); C.guard(1.6); tell(STAGE.hit2); } else if (hits === 12) { C.rage(1.5); C.quiet(); tell(STAGE.hit3); } else if (hits >= 16) { ko = 1; hits = 0; C.quiet(); C.stars(5.2); A.play('n_bell', { vol: .8 }); A.play('boom', { vol: .5, rate: 1.4 }); G.shake = Math.max(G.shake, .8); say(STAGE.ko[0], 3); C.do('dizzy', 2.6, () => { if (!ko) return; A.play('slam', { vol: .7 }); G.shake = .9; C.do('duck', 2.2, () => { if (!ko) return; ko = angry = 0; C.stars(0); C.mood('smirk', 2.5); tell(STAGE.up); }); }); }
      else { if (hits > 5) C.guard(1); C.ouch(); if (hits === 5 || hits === 9) { C.do('swipe', .7); A.play('zip', { vol: .4, rate: 1.5 }); } } return true;
    },
    move(x, y) { if (down) { down.far = Math.max(down.far || 0, Math.hypot(x - down.x, y - down.y)); down.cx = x; down.cy = y; } },
    up() { if (down?.pet) { C.mood('smirk', 1.2); wait = 6; } down = null; C.eyeOn(null); },
    // every frame while the player is thinking. aim is null when no finger is pulling
    think(dt, aim, pow, lined, food) {
      if (since > 0) { since -= dt; if (since <= 0) { if (angry && !ko) { angry = 0; tell(STAGE.calm); C.do('shrug', 1.2); } hits = 0; } }
      if (ko) return; if (down && aim === null) {               // his eyes follow the finger; a long, still touch is a stroke
        down.t += dt; const c = spotOf(C.face()); C.eyeOn(((down.cx ?? down.x) - c.x) / (W * .4), (c.y - (down.cy ?? down.y)) / (H * .3)); if (down.h && down.t > .55 && !(down.far > 26)) { down.pet -= dt; C.mood('joy', .6); if (down.pet <= 0) { down.pet = 1.5; A.play('purr', { vol: .85 }); G.fxp.emit('glow', 5, C.face(), { color: ['#ff9ec4', '#ffd0e2'], speed: 1.2, up: 1.6, size: .45, life: .9, grav: 1.5 }); if (strokes++ % 3 === 0) tell(LINES.pet); } } return; }
      if (aim !== null) { if (trick) { trick = ''; C.stop(); } wait = 5.5; aimT += dt; const at = Math.abs(aim) < .11 && pow > .9 && !lined; atHim = at ? atHim + dt : 0; if (atHim > .3 && ready('duck', 26)) { C.do('duck', 1.7); tell(LINES.duck); } else if (lined > wasLined && ready('gold', 11)) { C.do('beg', 1.3); if (Math.random() < .6) tell(LINES.gold); } else if (aimT > 6.5 && !C.talking && ready('dither', 24)) { C.do('drum', 1.8); tell(LINES.dither); } wasLined = lined; wasPow = Math.max(wasPow, pow); return; }
      if (wasPow > .45 && ready('chicken', 20)) { C.do('shrug', 1.1); tell(LINES.chicken); } wasPow = aimT = atHim = wasLined = 0;
      if (C.talking || trick) return; wait -= dt; if (wait > 0) return; wait = 6 + Math.random() * 3; if (!bag.length) bag = TRICKS.slice().sort(() => Math.random() - .5); P.start(bag.pop(), food);
    },
    start(n, food) {
      trick = n; const end = () => { if (trick === n) trick = ''; };
      if (n === 'knock') { C.do(n, 2.8, end); G.wait(.5, () => { if (trick !== n) return; for (const d of [0, .16, .32]) G.wait(d, () => { if (trick === n) { A.play('tap', { vol: .9, rate: .7 }); G.shake = Math.max(G.shake, .12); } }); }); G.wait(.95, () => trick === n && tell(LINES.knock)); }
      else if (n === 'splat') { C.do(n, 3.0, end); G.wait(.6, () => { if (trick !== n) return; A.play('goo', { vol: .9 }); A.play('slam', { vol: .5 }); G.shake = 1.2; G.buzz(30); }); G.wait(1.3, () => trick === n && A.play('zip', { vol: .3, rate: .45 })); G.wait(1.15, () => trick === n && tell(LINES.splat)); }
      else if (n === 'boo') { C.do(n, 2.4, end); G.wait(1.25, () => { if (trick === n) { A.play('launch', { vol: .4, rate: 1.4 }); G.shake = Math.max(G.shake, .5); tell(LINES.boo); } }); }
      else if (n === 'nudge') { C.do(n, 2.8, end); G.wait(1.25, () => { if (trick !== n) return; const q = food().filter(q => !q.spice).sort((a, b) => a.z - b.z)[0], o = q && G.food.slots.get(q.id); if (o) { o.jvx += 5; o.sv -= 3; } A.play('goo', { vol: .5, rate: 1.5 }); }); G.wait(1.9, () => trick === n && tell(LINES.nudge)); }
      else if (n === 'stare') { say(pick(LINES.stare), 2); C.do(n, 4.2, () => { if (trick !== n) return; end(); C.mood('smirk', 2); tell(LINES.starewin); }); }
      else if (n === 'drum') { C.do(n, 2.6, end); for (let i = 0; i < 12; i++) G.wait(.2 + i * .16, () => { if (trick === n) A.play('tap', { vol: .22, rate: 1.4 + i % 4 * .12 }); }); G.wait(.7, () => trick === n && tell(LINES.drum)); }
      else C.do(n, 2.6, end);
    }
  };
}
