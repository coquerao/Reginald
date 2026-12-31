"""Reginald's speaking voice, chewing, pinball parts, the silver dish cover, and one extra music layer for each place."""
src=open(__file__.replace('voice_and_pinball','music_and_effects')).read(); exec(src.split("if 'song' in sys.argv")[0])
import os
B4=440*2**((57-69)/12)
# twelve haughty little cat syllables; the game strings them together while he talks
SY=[('n','i','a'),('w','a','o'),('n','e','e'),('u','o','a'),('n','a','a'),('i','e','a'),('u','a','u'),('n','o','o'),('e','a','e'),('n','i','i'),('o','a','o'),('i','a','u')]
for i,(a,b,c) in enumerate(SY):
    f=B4*2**([0,2,-1,3,0,-2,4,1,-3,2,0,5][i]/12); a='u' if a=='w' else a; fx(f'v{i}',lay(.24,(0,1,S(sing([(0,f*.9),(.35,f*1.08),(1,f*.88)],.13+.012*(i%4),[(0,a),(.3,b),(1,c)],[(0,0),(.12,.9),(.7,1),(1,0)],vib=(9,.01),breath=.12,scale=1.02)))),.05,.25)
for i in range(3):
    w=[.0,.17]; fx(f'nyom{i+1}',lay(.46,(0,.85,S(sing([(0,210+i*24),(.4,260+i*20),(1,190+i*18)],.24,[(0,'n'),(.25,'i'),(.6,'o'),(1,'n')],breath=.18,scale=1.05))),(.02,.5,nz(.07,500,2600,30)),(.12,.6,nz(.09,300,1700,26)),(.13,.5,sweep(420,160,.08,24))),.05,.45)
fx('mmm',lay(1.2,(0,1,S(sing([(0,240),(.3,330),(.7,300),(1,210)],1.0,[(0,'n'),(.3,'n'),(.6,'u'),(1,'n')],vib=(6,.03),breath=.06)))),.15,1.1)
fx('blech',lay(1.0,(0,1,S(sing([(0,430),(.2,520),(.6,330),(1,220)],.75,[(0,'i'),(.35,'e'),(.7,'a'),(1,'e')],vib=(17,.09),breath=.5,scale=1.1))),(.1,.3,nz(.5,900,5000,5))),.12,.9)
fx('ooh',lay(1.0,(0,1,S(sing([(0,280),(.4,520),(1,430)],.7,[(0,'u'),(1,'o')],vib=(6,.02),breath=.1)))),.15,.9)
fx('bump',lay(.7,(0,1.1,sweep(760,190,.12,18)),(0,.55,T_(9,[(0,'F6',.3),(0,'C7',.2)],.55)),(0,.6,S(np.sin(2*np.pi*np.cumsum(520+260*np.sin(2*np.pi*23*tt(.4))*np.exp(-tt(.4)*7))/SR)*np.exp(-tt(.4)*11))),(0,.5,nz(.02,1500,9000,150))),.12,.6)
fx('zip',lay(.7,(0,1,sweep(240,2300,.26,3.2)),(0,.7,nz(.36,1200,9000,6,.05)),(.05,.4,T_(12,ns(['F5','Ab5','C6','F6'],.12,.035),.4))),.15,.6)
fx('goo',lay(.7,(0,1,sweep(330,70,.32,6)),(.02,.8,nz(.22,200,1500,11)),(.16,.7,sweep(120,260,.12,12)),(.3,.4,sweep(200,90,.12,16))),.06,.55)
fx('warp',lay(1.0,(0,.8,S(np.sin(2*np.pi*np.cumsum(500+420*np.sin(2*np.pi*9*tt(.6)))/SR)*np.exp(-tt(.6)*4))),(0,.6,sweep(1600,240,.3,5)),(.18,.7,sweep(260,1900,.3,5)),(.2,.5,T_(14,[(0,'C7',.3)],.6))),.3,.9)
u=tt(1.6); fx('cloche',lay(1.8,(0,1.3,sweep(210,45,.4,8)),(0,.9,nz(.05,900,9000,70)),(.0,1,S(sum(a*np.sin(2*np.pi*f*u)*np.exp(-u*k) for f,k,a in((412,2.6,1),(987,3.2,.8),(1630,4,.6),(2417,5,.5),(3390,7,.35)))))),.35,1.6)
fx('lift',lay(1.1,(0,.8,nz(.7,500,7000,3.5,.25)),(.0,.5,sweep(200,900,.5,2.5)),(.25,.7,T_(9,ns(['C6','F6','Ab6','C7'],.4,.07),.8))),.35,1)
fx('pull',lay(.35,(0,.8,S(np.sin(2*np.pi*np.cumsum(150+190*tt(.28)/.28+14*np.sin(2*np.pi*38*tt(.28)))/SR)*np.sin(np.pi*tt(.28)/.28)**.6*.7)),(0,.3,nz(.2,300,1400,10))),.03,.3)
fx('mission',lay(1.8,(0,1,T_(61,ns(['C5','F5','A5'],.14,.11)+[(.36,'C6',.8),(.36,'A5',.8),(.36,'F5',.8)],1.5)),(.36,.7,T_(9,ns(['F6','A6','C7'],.6,.05),1.2)),(.36,.6,sweep(150,48,.3,9))),.3,1.3)
fx('fire',lay(1.2,(0,1,nz(.9,180,2600,3.2,.08)),(0,.6,S(sing([(0,340),(.3,720),(1,650)],.7,[(0,'a'),(1,'a')],vib=(13,.06),breath=.8,scale=1.1)))),.15,1)
def place(kind):
    s=Song(120,64); random.seed(5)
    if kind=='garden': s.track('a',108,.55,-.3,.4); s.track('b',10,.5,.3,.5)
    if kind=='royal': s.track('a',6,.55,-.25,.3); s.track('b',48,.35,.2,.4)
    if kind=='ice': s.track('a',8,.6,.25,.55); s.track('b',88,.26,-.1,.6)
    if kind=='moon': s.track('a',80,.16,.2,.6,lp=2600); s.track('b',89,.4,-.1,.5); s.track('c',14,.25,.3,.6)
    for i,(b,c) in enumerate(CH):
        t=i*4; up=[n(x)+12 for x in c]
        if kind=='garden': [s.add('a',t+k*.5+(sw if k%2 else 0),up[[0,2,1,3,2,1,3,2][k]%len(up)]+(12 if k in(3,6) else 0),.3,58+8*(k%2==0)) for k in range(8) if (k+i)%5]; s.add('b',t+(1 if i%2 else 3),up[-1]+12,.6,50)
        if kind=='royal': [s.add('a',t+k*.5,([n(b)+24]+up)[[0,1,2,3,2,1,3,2][k]%(len(up)+1)],.3,66) for k in range(8)]; s.seq('b',t,4,[c],50,3.8)
        if kind=='ice': [s.add('a',t+k*.75,up[(k*2+i)%len(up)]+12+(12 if k==3 else 0),.5,56) for k in range(5)]; s.seq('b',t,4,[c[1:]],48,3.9)
        if kind=='moon': s.seq('b',t,4,[c],52,3.9); [s.add('a',t+k,up[(i+j)%len(up)]+(12 if i%4==3 else 0),d,60) for j,(k,d) in enumerate([(0,1.4),(1.5,.4),(2,1.8)])]; s.add('c',t+2.5,up[0]+24,1,46)
    return s
for k in('garden','royal','ice','moon'): z=place(k).mix(rsec=1.8); m.save('p_'+k,z,br='72k'); print(k,len(z)/SR,flush=True)
print(len(os.listdir(m.OUT)),sum(os.path.getsize(m.OUT+'/'+f) for f in os.listdir(m.OUT))//1024,'K')
