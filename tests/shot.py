import sys, asyncio, json
from playwright.async_api import async_playwright
# shot.py script.js outprefix [w h dpr]
async def main():
    js,out=sys.argv[1:3]; w,h=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (390,844); dp=float(sys.argv[5]) if len(sys.argv)>5 else 1.5
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=dp,has_touch=w<700,is_mobile=w<700); pg=await c.new_page(); log=[]
        pg.on('console',lambda m:log.append(m.text[:600]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'deprecated' not in m.text else None); pg.on('pageerror',lambda e:log.append('ERR '+str(e)+str(e.stack)[:300]))
        await pg.add_init_script("window.__hold=1"); await pg.goto('http://localhost:8125/index.html'); 
        try: await pg.wait_for_function("document.querySelector('#loading').hidden",timeout=60000)
        except Exception as e: log.append('LOAD FAIL')
        await pg.evaluate("window.adv=(s,f=1/40)=>{for(let i=0;i<s/f;i++)G.dev.frame(f);G.dev.draw()};window.nap=ms=>new Promise(r=>setTimeout(r,ms));A.beat=()=>G.time*2")
        n=[0]
        async def snap(t=''): n[0]+=1; await pg.screenshot(path=f'{out}{t or n[0]}.png')
        await pg.expose_function('snap',snap)
        try: r=await pg.evaluate("(async()=>{"+open(js).read()+"})()"); print(json.dumps(r)[:1800] if r is not None else '')
        except Exception as e: print('SCRIPT',str(e)[:500])
        print('\n'.join(log[:10])); await b.close()
asyncio.run(main())
