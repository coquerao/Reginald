# What happens in the demo video, shot by shot (used by make_trailer.py).
async def film():
    P = "const $=q=>document.querySelector(q);"
    # 1. eyes in the dark, the light, and the dare
    await js("(async()=>{ LINES.intro[2]=LINES.intro[3]=LINES.intro[1]; G.save.met=1; G.dev.wake(); await nap(300); })()"); mark('dare'); await roll(.8); await js(P + "$('#wake').click()"); await roll(9.6, "document.querySelector('#wake').hidden")
    async def level(n, want, look=None):                  # a table that is ready to throw, and a good throw for it
        await js("(async()=>{ const s=G.save; s.told=s.t1=s.t2=s.t3=s.t4=1; s.tour={}; %s; if(G.stage.on)G.dressing.close(); G.zoom(1,1); G.dev.tour(%d); await nap(900); })()" % (f"Object.assign(s.look,{look}); G.cat.dress(s.look)" if look else '', n)); await off(9, "G.dev.mode==='aim'"); await off(.8); await js("(async()=>{G.zoom(1,1); G.cat.quiet(); await nap(200)})()")
        r = await js(f"(()=>{{ const r=bestThrow({want}); window.TH=r; return r; }})()"); print('   throw', r, flush=True)
    pull = "(()=>{ let k=0; const o=window.onstep; window.onstep=()=>{ o(); if(k<34&&G.dev.mode==='aim'){ k++; const t=Math.min(1,k/28), e=t*t*(3-2*t); G.dev.aim=TH[0]*(1.5-.5*e)*(e>.02?1:.3); G.dev.pow=.15+(TH[1]-.15)*e; if(k===34){ window.onstep=o; G.dev.aim=null; G.dev.fire(TH[0],TH[1]); } } }; })()"
    # 2. a throw with a perfect half and plenty of cuts, then the dance
    await level(2, "q=>(q.perf?20:0)+(q.perf&&q.first<1.6?30:0)+q.c+q.sw*3"); mark('cut'); await js("cap('Pull back. <b>Let go.</b>')"); await js(pull); await roll(1.3); await js("cap('')"); await roll(3.0)
    await js("cap('Cut it perfectly in half…')"); await roll(1.5); await js("cap('…and he <b>dances</b>'); G.zoom(1.9); G.set.disco=2.4; G.confetti(60); G.cat.dance(2.4,'floss'); G.cat.say(LINES.streak[1])"); await roll(2.4); await js("cap(''); G.zoom(1,1)")
    # 3. dinner, close up
    mark('dinner'); await js("G.cat.calm(); G.zoom(2.3,0,.45); cap('Then he eats it. <b>All of it.</b>')"); await js("(()=>{ let k=0; const o=window.onstep; window.FEAST=()=>{ window.onstep=o; }; window.onstep=()=>{ o(); k++; if(k===16||k===86) G.cat.coming(.42); if(k===42||k===110) G.cat.bite('cake',['#ff9ac0','#fff0d8','#e0304a'],2); }; })()"); await roll(3.1); await js("cap(''); FEAST(); G.cat.gulp()"); await roll(1.3)
    # 4. the dressing room
    own = "for(const k of ['hat:tophat','hat:propeller','hat:unicorn','face:clown','eyes:googly','eyes:shades','fur:pink','pat:rainbow','body:tutu','back:cape','body:duck','feet:bunny','feet:skates','back:balloons']) G.save.own[k]=1;"
    await js("(async()=>{ G.save.coins=640; for(const k of ['hat','eyes','neck','face','body','back','feet','hold']) G.save.look[k]='none'; G.cat.dress(G.save.look); G.zoom(1,1); G.dev.title(); " + own + " document.querySelector('#dressb').click(); await nap(700); })()"); mark('dressing room'); await js("G.cat.stop(); G.cat.quiet(); cap('Dress him up. He has <b>opinions.</b>',1)"); await roll(1.2); await js("cap('')")
    for s, k, d in [('hat', 'tophat', 1.7), ('eyes', 'googly', 1.9), ('body', 'tutu', 2.3)]: await js(P + f"$('#ctabs [data-s={s}]').click(); G.dev.wearIt('{s}','{k}'); $('#crack .on')?.scrollIntoView({{inline:'center',block:'nearest'}})"); await js('nap(500)'); await roll(d)
    await js(P + "G.cat.quiet(); for(const [s,k] of [['fur','pink'],['hat','propeller'],['feet','bunny'],['back','cape']]) G.save.look[s]=k; G.cat.dress(G.save.look); $('#closet').classList.add('bare'); G.stage.up(0); G.stage.disco=4; G.cat.dance(2.1,'groove'); G.confetti(50); G.stage.go([0,1.8,10.5],[0,3,0],0,30); G.stage.go([1.5,3,11.5],[0,3,0],1,30)"); await roll(2.0)
    # 5. the places
    looks = [None, "{fur:'blue',pat:'plain',hat:'cowboy',eyes:'none',face:'none',neck:'scarf',body:'none',back:'none',feet:'none'}", "{hat:'crown',eyes:'monocle',neck:'pearls'}", "{hat:'party',eyes:'heart',neck:'bow',back:'balloons'}", "{hat:'helmet',eyes:'none',neck:'none',back:'jet'}"]
    names = ['', 'A moonlit garden', 'A royal banquet', 'An ice palace', 'The moon. <b>Obviously.</b>']
    for i in (1, 2, 3, 4): await level(i * 12 + 4, "q=>q.c+q.perf*4", looks[i]); mark(names[i]); await js(f"cap('{names[i]}'); G.dev.fire(TH[0],TH[1])"); await roll(1.6)
    # 6. the end card
    await js("(async()=>{ cap(''); G.save.look={fur:'blue',pat:'plain',iris:'amber',hat:'tophat',eyes:'monocle',face:'none',neck:'bow',body:'none',back:'none',feet:'none',hold:'none'}; G.cat.dress(G.save.look); G.dev.title(); document.querySelector('#title').hidden=true; G.stage.open('intro'); G.stage.light(1,1); G.stage.up(.13,1); G.cat.calm(); G.cat.turn(0); G.stage.go([1.6,2.6,13.4],[0,3.1,0],0,30); G.stage.go([0,3.3,12.2],[0,3.2,0],.8,30); await nap(500); })()"); mark('end card'); await js("A.hush=0; fin(); G.cat.laugh(3.2,LINES.laugh[0])"); await roll(3.6)
