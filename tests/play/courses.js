const $=s=>document.querySelector(s); const sv=G.save; sv.told=sv.t1=sv.t2=sv.t3=sv.t4=1;sv.runs=1; $('#play').click(); await nap(200); const out=[]; let last=0,guard=0;
while(guard++<1500){ const m=G.dev.mode,S=G.dev.S; if(m==='aim'){ S.target=Math.min(S.target,S.course*150); if(S.course!==last){last=S.course; adv(1.5); await snap('c'+last);} if(S.course>11)break; let a=0,n=-1; for(let i=0;i<20;i++){const x=Math.random()*2-1,l=Kitchen.lined(S,x,2).length;if(l>n){n=l;a=x}} G.dev.fire(a,Math.random()); }
 else if(m==='fly'){ if(Kitchen.reach(S)&&S.wheels[0].z<-4.8)G.dev.spin(); else if(S.spins&&Math.random()<.02)G.dev.spin(); adv(.12); }
 else if(m==='shop'){ await nap(60); const c=[...document.querySelectorAll('#cards .card:not(.sel)')]; G.dev.take([...document.querySelectorAll('#cards .card')].indexOf(c[0])); await nap(document.querySelector('.recipe')?2500:480); adv(.1); }
 else if(m==='crown'){ out.push('crown'); $('#onward').click(); }
 else if(m==='end'){ out.push('end at '+S.course); break; }
 else { await nap(15); adv(.35); } }
return [out,G.dev.mode,G.dev.S.course,Object.keys(sv.recipes),guard,G.food.slots.size,R.info.memory,A.spot]
