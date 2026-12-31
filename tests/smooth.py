"""Measures how smoothly Reginald moves: for every movement the biggest jerk, where it happens, and the top speed. python3 tests/smooth.py"""
import asyncio, json
from playwright.async_api import async_playwright
JS='''async()=>{const out=[];const v=()=>new T.Vector3(),B=G.rig.bones,q0={},P={};const names=['paw0','paw1','fore0','fore1','head','foot0','foot1','chest'];
const scan=(label,start,d)=>{G.cat.calm();G.cat.turn(0);for(let i=0;i<90;i++){G.time+=1/60;G.cat.frame(1/60,0,0)}start();let pv={},pp={},mx={},ma=0,wa='',ms=0;for(let i=0;i<d*60;i++){G.time+=1/60;G.cat.frame(1/60,0,0);G.rig.root.updateMatrixWorld(true);for(const n of names){const p=B[n].getWorldPosition(v());if(pp[n]){const s=p.clone().sub(pp[n]).multiplyScalar(60);if(pv[n]){const a=s.clone().sub(pv[n]).length()*60;if(a>ma){ma=a;wa=n+'@'+(i/60).toFixed(2)}ms=Math.max(ms,s.length())}pv[n]=s}pp[n]=p}}out.push([label,Math.round(ma),wa,+ms.toFixed(1)])};
for(const n of Object.keys(G.cat.Z)){const d=n==='sneeze'||n==='gulp'?1.4:2.4;scan(n,()=>G.cat.do(n,d),d+.7)}
for(const [s,k] of [['hat','tophat'],['eyes','shades'],['face','mousta'],['neck','tie'],['body','tutu'],['back','cape'],['feet','boots'],['hold','spoon'],['fur','pink'],['iris','green'],['hat','none'],['feet','none'],['body','none']])scan('DON '+s+' '+k,()=>G.cat.don(s,k),2.3);
return out.sort((a,b)=>b[1]-a[1])}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':300,'height':300}); pg.on('pageerror',lambda e:print('ERR',str(e)[:300]) if 'getContext' not in str(e) else None)
        await pg.goto('http://localhost:8125/tests/cat.html'); await pg.wait_for_function('window.ok||window.err',timeout=60000); print(await pg.evaluate('window.err')); await pg.evaluate("wear({hat:'none',eyes:'none',neck:'none'})")
        for r in await pg.evaluate(JS): print(r)
        await b.close()
asyncio.run(main())
