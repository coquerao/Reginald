import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,has_touch=True,is_mobile=True); pg=await c.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)+str(e.stack)[:500]))
        await pg.goto('http://localhost:8125/index.html'); await pg.wait_for_function("document.querySelector('#loading').hidden",timeout=90000)
        s='()=>[visualViewport.scale, visualViewport.width]'; cdp=await c.new_cdp_session(pg)
        async def tap(x,y):
            await cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]}); await cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        await tap(195,400); await asyncio.sleep(.1); await tap(195,400); await asyncio.sleep(2); print('wake closed by quick double tap:',await pg.evaluate("document.querySelector('#wake').hidden"), await pg.evaluate(s))
        await pg.evaluate("window.CL=0; document.querySelector('#menub,#pause,button').addEventListener('click',()=>CL++)")
        await pg.evaluate("document.querySelector('#dressb').click()"); await asyncio.sleep(6)
        await pg.evaluate("window.N=0; document.querySelector('#ctabs').addEventListener('click',()=>N++,true)"); r=await pg.evaluate("(()=>{const b=document.querySelectorAll('#ctabs button')[1].getBoundingClientRect();return [b.x+20,b.y+15]})()")
        for _ in range(4): await tap(*r); await asyncio.sleep(.12)
        for _ in range(6): await tap(180,180); await asyncio.sleep(.09)
        await cdp.send('Input.synthesizePinchGesture',{'x':195,'y':300,'scaleFactor':2}); await asyncio.sleep(.5)
        print('4 quick taps on a tab counted:',await pg.evaluate('N'),'scale',await pg.evaluate(s),errs); await b.close()
asyncio.run(main())
