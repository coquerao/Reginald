"""Plays with real touches in Chromium: python3 tests/touch.py WIDTH HEIGHT TAG [tour|endless] [throws]. Pictures go to /tmp/r_TAG_*.png."""
import asyncio, sys
from playwright.async_api import async_playwright
W,H=int(sys.argv[1]),int(sys.argv[2]); tag=sys.argv[3]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1,has_touch=True,is_mobile=True); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)+str(e.stack)[:200])); pg.on('response',lambda r:er.append(f'{r.status} {r.url}') if r.status>399 else None)
        await pg.goto('http://localhost:8125/index.html'); await pg.wait_for_function("document.querySelector('#loading').hidden",timeout=60000); await pg.screenshot(path=f'/tmp/r_{tag}_title.png'); await pg.evaluate('dpr=.35;R.shadowMap.enabled=false;G.size()'); cdp=await c.new_cdp_session(pg)
        async def drag(x,y,dx,dy,n=6,hold=0):
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]})
            for i in range(1,n+1): await cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx*i/n,'y':y+dy*i/n}]}); await pg.wait_for_timeout(20)
            if hold: await pg.wait_for_timeout(300); await pg.screenshot(path=f'/tmp/r_{tag}_aim.png')
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        mode=sys.argv[4] if len(sys.argv)>4 else 'tour'
        await pg.tap('#wake'); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'/tmp/r_{tag}_dare.png'); await pg.wait_for_timeout(500); await pg.evaluate("document.querySelector('#wake').hidden||document.querySelector('#wake').click()"); await pg.wait_for_timeout(900); await pg.screenshot(path=f'/tmp/r_{tag}_title.png'); await pg.tap('#play' if mode=='tour' else '#endless'); await pg.wait_for_timeout(2600); print('mode',await pg.evaluate('G.dev.mode'),'audio',await pg.evaluate('[A.ctx.state,Object.keys(A.layers).length]'))
        for t in range(int(sys.argv[5]) if len(sys.argv)>5 else 9):
            for _ in range(60):
                m=await pg.evaluate('G.dev.mode'); m!='talk' or await pg.evaluate('G.dev.next()')
                if m in('aim','shop','end','level'): break
                await pg.wait_for_timeout(400)
            if m=='aim':
                await drag(W/2,H*.72,[-70,40,-20,90][t%4],110,hold=t==0); await pg.wait_for_timeout(700); m2=await pg.evaluate('G.dev.mode'); await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':W/2,'y':H*.6}]}); await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]}); print('throw',t,m2,await pg.evaluate('[G.dev.S.course,G.dev.S.throws,G.dev.S.combo,G.dev.S.spins]'))
            elif m=='level': await pg.wait_for_timeout(1500); await pg.screenshot(path=f'/tmp/r_{tag}_level.png'); print('level',await pg.evaluate('[G.dev.S.tour.n+1,G.save.tour,G.save.coins]')); await pg.tap('#lnext:not([hidden]),#lagain'); await pg.wait_for_timeout(3500)
            elif m=='shop': await pg.wait_for_timeout(600); await pg.screenshot(path=f'/tmp/r_{tag}_shop.png'); await pg.tap('#cards .card:not(.sel)'); await pg.wait_for_timeout(900); print('took',await pg.evaluate('G.dev.S.items'))
            elif m=='end': await pg.wait_for_timeout(2500); await pg.screenshot(path=f'/tmp/r_{tag}_end.png'); print('end',await pg.evaluate("[document.querySelector('#endscore').textContent,document.querySelector('#end .sheet').scrollHeight,innerHeight]")); await pg.tap('#again'); await pg.wait_for_timeout(1500)
        print('errors',er[:6]); await b.close()
asyncio.run(main())
