# What happens in the demo video, shot by shot (used by make_trailer.py).
async def film():
    # 1. eyes in the dark, and the dare
    await js("LINES.intro.length = 1; G.dev.wake()"); mark('dare'); await roll(.7); await js("document.querySelector('#wake').click()"); await roll(3.3); await js("document.querySelector('#wake').hidden||document.querySelector('#wake').click()"); await off(1)
    # 2. a throw with a perfect half and plenty of cuts
    async def level(n, want, look=None):
        await js("(async()=>{ const s=G.save; s.told=s.t1=s.t2=s.t3=s.t4=1; s.tour={}; %s; G.zoom(1,1); G.dev.tour(%d); await nap(900); })()" % (f"Object.assign(s.look,{look}); G.cat.dress(s.look)" if look else '', n)); await off(9,"G.dev.mode==='aim'"); await off(.8); await js("G.zoom(1,1); nap(300)")
        r = await js(f"(()=>{{ const r=bestThrow({want}); window.TH=r; return r; }})()"); print('   throw', r, flush=True); return r
    pull = "(()=>{ let k=0; const o=window.onstep; window.onstep=()=>{ o(); if(k<42&&G.dev.mode==='aim'){ k++; const t=Math.min(1,k/34), e=t*t*(3-2*t); G.dev.aim=TH[0]*(1.5-.5*e)*(e>.02?1:.3); G.dev.pow=.15+(TH[1]-.15)*e; if(k===42){ window.onstep=o; G.dev.aim=null; G.dev.fire(TH[0],TH[1]); } } }; })()"
    await level(2, "q=>(q.perf?20:0)+(q.perf&&q.first<1.6?30:0)+q.c-(q.sec>6?5:0)"); mark('cut'); await js("cap('Pull back. <b>Let go.</b>')"); await js(pull); await roll(1.3); await js("cap('')"); await roll(4.4, "G.dev.mode!=='fly'")
    await js("cap('Perfect halves drive him <b>wild</b>')"); await js("G.cat.dance(2.6); G.set.disco=2.6; G.confetti(60); G.cat.say(LINES.streak[1])"); await roll(2.6); await js("cap('')")
    # 3. the glove
    await level(8, "q=>q.sw*14+q.c+(q.perf?6:0)"); mark('glove'); await js(pull); await roll(1.0); await js("cap('He <b>hits it back</b>')"); await roll(4.0, "G.dev.mode!=='fly'&&G.dev.mode!=='aim'"); await js("cap('')")
    # 4. dinner, close up
    mark('dinner'); await js("G.cat.calm(); G.zoom(2.15,0,.45); cap('Then he eats it. <b>All of it.</b>')"); await js("(()=>{ let k=0; const o=window.onstep; window.FEAST=()=>{ window.onstep=o; }; window.onstep=()=>{ o(); k++; if(k===14||k===78) G.cat.coming(.42); if(k===38||k===100) G.cat.bite('cake',['#ff9ac0','#fff0d8','#e0304a'],2); }; })()"); await roll(3.2); await js("cap(''); FEAST(); G.cat.gulp()"); await roll(1.3)
    # 5. the dressing room
    await js("(async()=>{ G.save.coins=950; for(const k of ['hat','eyes','neck','face']) G.save.look[k]='none'; G.cat.dress(G.save.look); G.zoom(1,1); G.dev.title(); for(const k of ['hat:tophat','hat:propeller','face:clown','eyes:shades','fur:pink']) G.save.own[k]=1; G.dev.closet(); for (const n of ['tophat','propeller','shades','clown','pearls']) await G.cat.cloth(n); await nap(300); })()"); mark('dressing room'); await js("G.cat.quiet(); cap('Dress him up. He has <b>opinions</b>',1)"); await roll(1.5); await js("cap('')")
    for s, k, d in [('hat', 'tophat', 1.7), ('face', 'clown', 1.9), ('hat', 'propeller', 1.9)]: await js(f"document.querySelector('#ctabs [data-s={s}]').click(); G.dev.wearIt('{s}','{k}'); document.querySelector('#crack .on')?.scrollIntoView({{inline:'center',block:'nearest'}})"); await js('nap(200)'); await roll(d)
    await js("G.dev.wearIt('fur','pink'); G.dev.wearIt('eyes','shades'); G.cat.quiet(); G.cat.dance(1.6); G.confetti(50); cap('')"); await roll(1.5)
    # 6. the places
    looks = [None, "{fur:'blue',pat:'plain',hat:'cowboy',eyes:'none',face:'none',neck:'scarf'}", "{hat:'crown',eyes:'monocle',neck:'bow'}", "{hat:'party',eyes:'heart',neck:'pearls'}", "{hat:'helmet',eyes:'none',neck:'none',face:'none'}"]
    names = ['', 'A moonlit garden', 'A royal banquet', 'An ice palace', 'The moon. <b>Obviously.</b>']
    for i in (1, 2, 3, 4):
        await level(i * 12 + 4, "q=>q.c+q.perf*4", looks[i]); mark(names[i]); await js(f"cap('{names[i]}'); G.dev.fire(TH[0],TH[1])"); await roll(1.75)
    await js("cap('')"); await roll(.4)
    # 7. the end card
    await js("(async()=>{ G.dev.tour(0); await nap(700); })()"); await off(9,"G.dev.mode==='aim'"); await js('G.zoom(1,1)'); await off(2); mark('end card'); await js("G.save.look.hat='none'; G.cat.dress({hat:'none',eyes:'monocle',neck:'bow',face:'none',fur:'blue'}); G.zoom(1.75,1,.36); document.querySelector('#hud').hidden=true; fin(); G.cat.feel('laugh',1.6,LINES.laugh[0])"); await roll(3.6)
