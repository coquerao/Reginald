// The two promises of the rules: a gold line always gives a perfect half, and no throw flies for ever.
{
// does the gold line keep its promise?
const K=require('../src/kitchen.js');let want=0,got=0,miss=0,n=0;for(let i=0;i<1500;i++){const s=K.make(i+1);let a=0,b=0;for(let k=0;k<30;k++){const x=(Math.random()*2-1)*1.1,m=K.lined(s,x).length;if(m>b){b=m;a=x}}if(!b)continue;s.spins=0;const L=new Set(K.lined(s,a).map(q=>q.id));K.launch(s,a);let ok=0;while(s.wheels.length&&s.wheels[0].hit<1){K.step(s)}for(const e of s.ev)if(e.k==='perfect')ok++;want+=b;got+=Math.min(b,ok);n++}console.log('promised',want,'kept',got,(100*got/want).toFixed(1)+'%');
}
{
const K=require('../src/kitchen.js');let mx=0,T=[];for(const c of[4,5,8,9,10])for(let i=0;i<250;i++){const s=K.make(i+1);while(s.course<c)K.next(s);K.launch(s,(Math.random()*2-1)*1.2,Math.random());let g=0;while(K.step(s)&&g++<90*200){if(K.reach(s)&&s.wheels[0].z<-5)K.swat(s)}T.push(s.t)}T.sort((a,b)=>a-b);console.log('seconds: median',T[T.length>>1].toFixed(1),'95%',T[T.length*.95|0].toFixed(1),'longest',T.at(-1).toFixed(1));
let w=0,n=0;for(let i=0;i<200;i++){const s=K.make(i+1);while(s.course<3)K.next(s);let b=0,a=0;for(let k=0;k<60;k++){const x=(Math.random()*2-1)*1.1,l=K.lined(s,x).length;if(l>b){b=l;a=x}}if(b<2)continue;const f=p=>{const c=K.load(K.dump(s));K.launch(c,a,p);let g=0;while(K.step(c)&&g++<4000)if(K.reach(c)&&c.wheels[0].z<-5)K.swat(c);return K.worth(c)};n++;if(f(.42)>f(1))w++}console.log('gentle wins with 2+ lined up',w,'of',n);
}
