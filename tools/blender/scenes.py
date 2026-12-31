# Five dining spots for Sir Reginald. `scenes.py PLACE` renders the place without its table (s_PLACE); with TOP=1 it renders
# only the table top, seen from straight above (t_PLACE). The game builds the table itself in 3D. Inside: 7 wide, 11.6 deep, floor at 0.
import sys, os, math as mm; MODE=sys.argv[1]; QQ=sys.argv[2] if len(sys.argv)>2 else '1'; sys.argv=[sys.argv[0],'A',QQ]
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pjel.py')).read(); head=src.split('if not B:\n',1)[0]; a,b=head.split('# ----- room'); room,cc=b.split('# ----- Sir Reginald')
HD={'shop':('hall',.55,1.2),'garden':('night',.35,.4),'royal':('hall',.35,2.4),'ice':('dawn',.55,1.0),'moon':('night',.3,2.0)}[MODE]
exec(a.replace("preset('hall',.55,rot=1.2)","preset('%s',%f,rot=%f)"%HD)+'pal=["#ff8fb1","#ffd27a","#9fe0c0","#f7efe4","#c98a5a","#ff6f61","#b9a5ff","#7a3f28"]; gm=[G(c,.35,sss=.2,coat=.4).m for c in pal]\n'+cc)
R=random.Random(11); W,D=3.5,5.8; TOP=os.environ.get('TOP')
def rim(m,r=.17,h=.62,z=.06,bev=.13):
    for x,y,sx,sy in((0,D+r,2*W+.62,.3),(0,-D-r,2*W+.62,.3),(W+r,0,.3,2*D+.62),(-W-r,0,.3,2*D+.62)): box(sx,sy,h,m,(x,y,z),bevel=bev,seg=6)
def corners(m,s=.27,z=.32): [ball(s,m,(sx*(W+.17),sy*(D+.17),z),sub=4) for sx in(-1,1) for sy in(-1,1)]
def floor(g): box(2*W+.5,2*D+.5,.3,g.m,(0,0,-.16),bevel=.05,seg=3)
def free(px,py,m=.5): return abs(px)>W+.6+m or abs(py)>D+.6+m
def out(n,xr=9.5,y0=-9,y1=14,m=.5):
    o=[]
    while len(o)<n:
        p=(R.uniform(-xr,xr),R.uniform(y0,y1))
        if free(*p,m) and not(abs(p[0])<2.6 and 5.8<p[1]<9.4): o.append(p)
    return o
def glowm(c,e,b=None): return G(b or c,.3,emit=e,ecol=c).m
if MODE=='shop':
    box(60,60,.5,marble(),(0,6,-.62)); en=G('#0d3f4f',.16,coat=.8); n=en.noise(26,3,.6); en.set('Base Color',en.ramp(n,[(.0,'#0a3645'),(.62,'#0f4a5b'),(.80,'#0f4a5b'),(.84,'#1d6a78')])); floor(en); rim(brass); corners(gold)
    wd=wood('#5a2f1c','#8a4e2b',(1,6,1)); box(40,1.6,.5,wd,(0,12.6,-.1),bevel=.08); box(40,.06,.12,gold,(0,11.78,.0)); box(40,.4,9,G('#1d5450',.7).m,(0,13.8,3)); x=-14
    while x<14:
        k=R.random(); m=R.choice(gm); m2=R.choice(gm); y=12.5
        if k<.35: [cyl(.55,.28,m if j%2 else m2,(x,y,.3+j*.29),bevel=.08,n=32) for j in range(R.choice([2,3,4]))]
        elif k<.65: cyl(.7,.85,m,(x,y,.58),bevel=.1,n=40); ball(.2,G('#d8142f',.1,coat=1).m,(x,y,1.18),sub=3)
        else: cyl(.38,.6,G('#f7efe4',.4).m,(x,y,.45),r2=.56,n=28); ball(.6,m,(x,y,.98),(1,1,.75),sub=4)
        x+=R.uniform(1.35,1.75)
    for i in range(46): ball(R.uniform(.05,.1),glowm('#ffc27a',26,'#ffd9a0'),(R.uniform(-13,13),R.uniform(10.8,11.4),R.uniform(.2,3.5)),sub=1)
    dish((-4.6,8.6,-.36),.95); [macaron((-4.6+x,8.6+y,-.18+z),c) for x,y,z,c in((-.35,0,0,'#ff9ebb'),(.4,.1,0,'#9fdcc0'),(.0,-.05,.33,'#ffd27a'))]; dish((4.7,8.7,-.36),1.0); cream((4.7,8.7,-.2),.75); strawberry((4.7,8.5,.5),.75,(.3,.2,0))
    for x,y,s,ro in((-3.3,7.6,.6,(1.4,.3,.7)),(3.3,7.5,.65,(1.3,0,-.6)),(5.0,2.0,.9,(1.4,.2,.3)),(5.7,1.4,.8,(1.5,0,1.2)),(-5.1,1.2,.85,(1.3,.2,2)),(-4.6,-6.4,.8,(1.3,.4,1)),(2.4,-7.0,.7,(1.4,.1,2.2))): strawberry((x,y,-.2),s,ro)
    for x,y,c in((-6.0,-1.2,'#c9a5f0'),(-5.2,-1.9,'#ff9ebb'),(6.0,-2.2,'#9fdcc0'),(5.2,-3.1,'#ffd27a'),(-1.6,-7.1,'#ff9ebb')): macaron((x,y,-.2),c,(0,0,0),1.0)
    area((-9,-6,14),(0,0,0),5,2600,'#ffe9cf'); area((10,-2,10),(0,1,0),4,1300,'#ffb3cf'); area((-6,13,10),(0,5,0),5,1200,'#9fdcff'); area((0,-14,6),(0,0,0),6,350,'#fff2e0'); FG=('#6a3a2a',.10)
if MODE=='garden':
    g=G('#1d4a2a',.95); n=g.noise(1.4,8,.65,.5); g.set('Base Color',g.ramp(n,[(.25,'#16402a'),(.5,'#2c7038'),(.75,'#4c9444')])); g.bump(g.noise(9,6),.8,.12); box(60,60,.5,g.m,(0,6,-.62))
    f=G('#2a1f5e',.42,coat=.5); n=f.noise(3,6,.6,.4,co=f.coord('Object',(1,.12,1))); f.set('Base Color',f.ramp(n,[(.3,'#2a2350'),(.6,'#3a3170'),(.85,'#4a3f8a')])); f.bump(n,.2,.02); floor(f); [box(.03,2*D+.1,.02,G('#15103a',.6).m,(x,0,.0)) for x in(-2.33,-1.17,0,1.17,2.33)]
    st=glowm('#ffe9a0',1.5); mo=G('#f3d98a',.35,emit=.35,ecol='#ffe9a0').m
    pts=[(1.25*mm.cos(a),1.25*mm.sin(a)) for a in [k*mm.pi/40 for k in range(-28,29)]]; inn=[(.52+1.0*mm.cos(a),1.0*mm.sin(a)) for a in [k*mm.pi/40 for k in range(-24,25)]]
    cres=[(-x,y+1.2) for x,y in pts]; cin=[(-x+1.0,y+1.2) for x,y in inn]; n_=min(len(cres),len(cin)); mesh([(cres[int(k*(len(cres)-1)/(n_-1))][0],cres[int(k*(len(cres)-1)/(n_-1))][1],.006) for k in range(n_)]+[(min(cin[k][0],9),cin[k][1],.006) for k in range(n_)],[(k,k+1,n_+k+1,n_+k) for k in range(n_-1)],mo) if 0 else [tube([(.9*mm.cos(a),.9*mm.sin(a)+1.2,.0) for a in [k*mm.pi/24 for k in range(48)]],.02,mo,closed=True),tube([(.78*mm.cos(a),.78*mm.sin(a)+1.2,.0) for a in [k*mm.pi/24 for k in range(48)]],.01,mo,closed=True)]
    def star(x,y,s): mesh([(x,y,.012)]+[(x+(s if k%2==0 else s*.4)*mm.sin(k*mm.pi/5),y+(s if k%2==0 else s*.4)*mm.cos(k*mm.pi/5),.008) for k in range(10)],[(0,k+1,(k+1)%10+1) for k in range(10)],st)
    star(0,1.2,.5); [star(sx*2.7,y,.2) for sx in(-1,1) for y in(-4.9,4.9)]; [star(sx*x,y,s) for sx in(-1,1) for x,y,s in((1.7,2.9,.12),(2.3,.9,.09),(1.3,-.9,.1),(2.2,-2.3,.14),(.8,-3.4,.1),(1.5,4.4,.1),(.7,3.3,.08))]; star(0,-4.9,.16)
    lg=wood('#4a2c18','#7a5030',(1,1,6)); [cyl(.3,2*D+1.1,lg,(sx*(W+.28),0,.12),(mm.pi/2,0,0),bevel=.05,n=40) for sx in(-1,1)]; [cyl(.3,2*W+1.1,lg,(0,sy*(D+.28),.14),(0,mm.pi/2,0),bevel=.05,n=40) for sy in(-1,1)]
    blade=[G(c,.7,sss=.1).m for c in('#2f7a35','#4c9a3f','#1f5e34','#6db84a')]
    for x,y in out(1500,9.5,-9.5,13.5,.05): h=R.uniform(.25,.75); cyl(R.uniform(.03,.055),h,R.choice(blade),(x,y,-.36+h/2),(R.uniform(-.35,.35),R.uniform(-.35,.35),0),r2=.003,n=5)
    for x,y in out(26,8.5,-8,12.5,.3)+[(-3.9,7.0),(3.9,7.2),(-4.7,9.6),(4.5,10.2)]:
        s=R.uniform(.35,.85); c=R.choice(['#ff4a6a','#ff8a3a','#7ff0ff','#c07aff']); gl=c in('#7ff0ff','#c07aff'); cyl(.16*s,.7*s,G('#f4e6cf',.6,sss=.3).m,(x,y,-.3+.35*s),r2=.12*s,n=20); ball(.45*s,glowm(c,2.4) if gl else G(c,.35,sss=.25,coat=.5).m,(x,y,-.25+.78*s),(1,1,.62),sub=4); [ball(.07*s,G('#fff6e6',.5).m,(x+.33*s*mm.cos(k),y+.33*s*mm.sin(k),-.25+.95*s),(1,1,.5),sub=2) for k in(0.4,2.2,4.1)] if not gl else point((x,y,.5*s),14,c,.2)
    for x,y in((-3.3,10.6),(3.2,11.0),(-6.4,8.4),(6.5,8.0),(-5.6,-2),(5.8,3)): cyl(.32,.7,glowm('#ffb347',7,'#ffd890'),(x,y,.2),n=8); cyl(.4,.1,brass,(x,y,-.2),n=8); cyl(.4,.16,brass,(x,y,.62),r2=.1,n=8); ring(.14,.025,brass,(x,y,.82),(mm.pi/2,0,0)); point((x,y,.4),90,'#ffb060',.3)
    for i in range(70): x,y=out(1,9,-8,13,.0)[0]; ball(R.uniform(.03,.06),glowm('#e8ff8a',30),(x,y,R.uniform(.2,2.6)),sub=1)
    [cyl(.7,9,wood('#2c1c14','#4a3020',(1,1,5)),(x,13.6,3.6),r2=.45,n=24) for x in(-8,-4.6,-1.2,2.4,5.8,9)]
    area((-8,-6,14),(0,0,0),6,1700,'#d0dcff'); area((8,2,12),(0,1,0),5,520,'#a890ff'); area((0,14,9),(0,6,0),6,700,'#7fffd0'); area((0,-14,7),(0,0,0),6,240,'#ffe0b0'); FG=('#0c2a3a',.22)
if MODE=='royal':
    v=G('#8c0f2a',.75,sheen=.35); n=v.noise(.3,3,.5,.6); v.set('Base Color',v.ramp(n,[(.3,'#5a0718'),(.7,'#8a0e26')])); v.bump(v.noise(.32,2,.4,.7),.8,.5); box(60,60,.5,v.m,(0,6,-.62))
    f=G('#0c1024',.10,coat=1); floor(f); 
    for k,(w,d) in enumerate(((3.2,5.5),(3.02,5.32))):
        for x,y,sx,sy in((0,d,2*w,.035),(0,-d,2*w,.035),(w,0,.035,2*d),(-w,0,.035,2*d)): box(sx,sy,.02,gold,(x,y,.0))
    for r in(.9,1.0,1.55): ring(r,.016,gold,(0,0,.0),n=96)
    for i in range(12): t_=i*mm.pi/6; tube([(mm.cos(t_)*1.0,mm.sin(t_)*1.0,.0),(mm.cos(t_+.26)*1.3,mm.sin(t_+.26)*1.3,.0),(mm.cos(t_)*1.55,mm.sin(t_)*1.55,.0)],.014,gold,smooth=True)
    [ring(.42,.016,gold,(sx*2.5,sy*4.8,.0),n=48) for sx in(-1,1) for sy in(-1,1)]
    rim(gold,bev=.10); [ball(.13,gold,(sx*(W+.17),-D+i*.58,.40),sub=3) for sx in(-1,1) for i in range(21)]; [ball(.13,gold,(-W+i*.62,sy*(D+.17),.40),sub=3) for sy in(-1,1) for i in range(11)]; corners(G('#c2183c',.05,trans=.4,coat=1).m,.33,.45)
    def cand(x,y,h):
        cyl(.42,.12,gold,(x,y,-.3),bevel=.04); cyl(.1,h,gold,(x,y,-.3+h/2)); ball(.17,gold,(x,y,-.3+h*.5)); cyl(.26,.08,gold,(x,y,-.26+h)); cyl(.13,.8,G('#fff4dc',.5,sss=.5).m,(x,y,.15+h)); ball(.11,glowm('#ffb347',60,'#ffe0a0'),(x,y,.68+h),(1,1,2.1),sub=3); point((x,y,.8+h),170,'#ffb060',.2)
    for x,y,h in((-3.7,8.4,1.3),(3.7,8.5,1.3),(-5.4,10.6,1.9),(5.4,10.4,1.9),(-2.2,11.8,1.7),(2.4,12.0,1.7),(-5.2,2.6,1.2),(5.3,-1.4,1.2),(-5.4,-5.0,1.2)): cand(x,y,h)
    for x,y in((-4.9,6.6),(5.0,6.4),(5.6,3.2),(-5.8,-1.4)): cyl(.3,.05,gold,(x,y,-.3)); cyl(.05,.6,gold,(x,y,0)); cyl(.22,.6,gold,(x,y,.6),r2=.36,bevel=.02); cyl(.32,.02,G('#7a0f2a',.05,coat=1).m,(x,y,.86))
    gr=[G(c,.12,sss=.4,coat=.8).m for c in('#6a2a9a','#8a3ab8','#4f8a2a')]
    for x,y,k in((-4.3,10.0,0),(4.2,10.0,2),(5.9,-4,1),(-6.4,5.4,0)): [ball(.19,gr[k],(x+R.gauss(0,.33),y+R.gauss(0,.33),-.2+R.uniform(0,.5)),sub=3) for _ in range(26)]
    [ball(R.uniform(.12,.2),G('#ff5a7a',.6,sss=.3).m,(x,y,-.33),(1,.75,.15),(R.uniform(-.4,.4),R.uniform(-.4,.4),R.uniform(0,6)),sub=3) for x,y in out(70,8,-8,12.5,.1)]
    [box(2.2,.2,7,G(c,.8,sheen=.8).m,(-9+i*2.1,13.6,3)) for i,c in enumerate(['#5a0a1c','#7a1028']*5)]
    area((-8,-6,14),(0,0,0),5,1700,'#ffd9a8'); area((9,-2,10),(0,1,0),4,900,'#ff9f8a'); area((-5,13,9),(0,5,0),5,900,'#ffcf8a'); area((0,-14,6),(0,0,0),6,300,'#fff2e0'); FG=('#5a1020',.12)
if MODE=='ice':
    s=G('#e6f3ff',.6,sss=.4,sheen=.3); n=s.noise(.7,6,.6,.6); s.set('Base Color',s.ramp(n,[(.3,'#a8c8ea'),(.7,'#e8f3ff')])); s.bump(s.noise(2.2,6),.7,.2); box(60,60,.5,s.m,(0,6,-.62))
    f=G('#3f8fc4',.10,coat=1); n=f.noise(.8,7,.6,.8); f.set('Base Color',f.ramp(n,[(.25,'#1f66a6'),(.55,'#2f82c0'),(.8,'#58a8dc')])); floor(f); wl=G('#e4f6ff',.35,emit=.25,ecol='#bfe8ff').m
    def flake(x,y,s,w):
        for k in range(6):
            a=k*mm.pi/3; u=(mm.cos(a),mm.sin(a)); tube([(x,y,.0),(x+u[0]*s,y+u[1]*s,.0)],w,wl)
            for d,l in((.45,.24),(.72,.18)):
                for sg in(-1,1): b=a+sg*mm.pi/3; tube([(x+u[0]*s*d,y+u[1]*s*d,.0),(x+u[0]*s*d+mm.cos(b)*s*l,y+u[1]*s*d+mm.sin(b)*s*l,.0)],w*.8,wl)
        ring(s*.2,w*.8,wl,(x,y,0),n=6)
    flake(0,.4,1.5,.026); [flake(sx*2.2,sy*4.6,.55,.016) for sx in(-1,1) for sy in(-1,1)]; ring(1.85,.018,wl,(0,.4,0)); [box(2*W-.7,.03,.02,wl,(0,sy*2.9,.0)) for sy in(-1,1)]
    ic=G('#a4d8fa',.07,trans=.45,ior=1.31,coat=1); ic.absorb('#5aaae8',.6); icm=ic.m
    for sx in(-1,1):
        for i in range(12): box(.5+R.uniform(-.05,.08),1.0,.6+R.uniform(0,.25),icm,(sx*(W+.27),-D+.45+i*.99,.12),(0,0,R.uniform(-.05,.05)),bevel=.08,seg=4)
    for sy in(-1,1):
        for i in range(7): box(1.0,.5+R.uniform(-.05,.08),.6+R.uniform(0,.25),icm,(-W+.1+i*1.0,sy*(D+.27),.12),(0,0,R.uniform(-.05,.05)),bevel=.08,seg=4)
    cr=G('#9fdcff',.04,trans=.7,ior=1.31,coat=1,emit=.15,ecol='#6fc8ff'); cr.absorb('#5fb8f0',.5)
    for x,y in out(30,8.5,-8,13,.4)+[(-3.6,8.0),(3.7,8.3),(-4.6,10.2),(4.4,10.6),(-2.6,11.8),(2.8,12.2)]:
        for k in range(R.choice([2,3,4])): h=R.uniform(.7,2.1); cyl(R.uniform(.14,.32),h,cr.m,(x+R.uniform(-.4,.4),y+R.uniform(-.4,.4),-.35+h/2),(R.uniform(-.3,.3),R.uniform(-.3,.3),R.uniform(0,3)),r2=.02,n=6,smooth=False)
    for x,y,s_ in((-5.7,6.4,.75),(5.8,5.6,.7),(5.9,-3.2,.7),(-6.0,-3.6,.65)):
        sm=G('#f6fbff',.7,sss=.5).m; ball(.62*s_,sm,(x,y,.1),(1,1,.95),sub=4); ball(.42*s_,sm,(x,y,.75*s_+.1),sub=4); cyl(.06*s_,.4*s_,G('#ff7a1c',.5).m,(x,y-.5*s_,.78*s_+.1),(mm.pi/2,0,0),r2=.005,n=12); [ball(.05*s_,G('#101820',.2).m,(x+sx*.15*s_,y-.37*s_,.92*s_+.1),sub=2) for sx in(-1,1)]; ring(.36*s_,.09*s_,G(R.choice(['#ff4a6a','#ffb52e']),.8,sheen=.5).m,(x,y,.47*s_+.1))
    for i in range(160): x,y=out(1,9,-8,13,.0)[0]; ball(R.uniform(.015,.035),glowm('#ffffff',6),(x,y,-.3+R.uniform(0,2.5)),sub=1)
    [ball(R.uniform(1.4,2.6),s.m,(x,13.4,-.4),(1.3,1,.7),sub=4) for x in(-9,-6,-3,0,3.2,6.4,9.4)]
    area((-8,-6,14),(0,0,0),6,1500,'#eaf6ff'); area((9,-1,11),(0,1,0),5,1000,'#c8a0ff'); area((-4,14,9),(0,5,0),6,1300,'#7fffd4'); area((0,-14,6),(0,0,0),6,300,'#ffe8d0'); FG=('#a8d4f0',.16)
if MODE=='moon':
    g=G('#8f8ca6',.95); n=g.noise(1.1,8,.65,.4); g.set('Base Color',g.ramp(n,[(.3,'#6b6886'),(.7,'#aaa6c4')])); g.bump(g.noise(3,8),.9,.2); box(60,24.5,.5,g.m,(0,-.6,-.62)); 
    for x,y in out(26,9.5,-9,10.8,.7): r=R.uniform(.35,1.1); ring(r,.16*r,g.m,(x,y,-.36),n=48); cyl(r*.95,.05,G('#5a5776',.95).m,(x,y,-.40),n=40)
    f=G('#1a1040',.06,coat=1); n=f.noise(1.1,7,.6,1.2); f.set('Base Color',f.ramp(n,[(.2,'#120a30'),(.55,'#25145c'),(.8,'#3a1f86')])); floor(f)
    ln=glowm('#8fd8ff',1.3); dt=glowm('#ffffff',4)
    for C in([(-2.4,4.6),(-1.5,3.7),(-.4,4.2),(.5,3.2),(1.7,3.8)],[(2.3,1.4),(1.2,.6),(1.9,-.8),(.6,-1.4)],[(-2.5,.4),(-1.6,-.9),(-2.2,-2.3),(-.9,-2.9)],[(.9,-3.9),(2.2,-3.2),(2.4,-4.8),(1.0,-5.2)]):
        tube([(x,y,-.004) for x,y in C],.011,ln); [ball(.05,dt,(x,y,.0),(1,1,.3),sub=2) for x,y in C]
    [ball(R.uniform(.008,.02),dt,(R.uniform(-3,3),R.uniform(-5.7,5.7),0),(1,1,.3),sub=1) for _ in range(120)]
    ch=G('#d6dcf0',.08,metal=1).m; rim(ch,bev=.14); ne=glowm('#ff4fd8',9); ne2=glowm('#4fe0ff',9); [tube([(sx*(W+.17),-D-.1,.39),(sx*(W+.17),D+.1,.39)],.035,ne) for sx in(-1,1)]; [tube([(-W-.1,sy*(D+.17),.39),(W+.1,sy*(D+.17),.39)],.035,ne2) for sy in(-1,1)]; corners(ch,.3,.32)
    ea=G('#2a6fd6',.3,coat=.6); n=ea.noise(1.1,6,.6,.5); ea.set('Base Color',ea.ramp(n,[(.45,'#1d5fd0'),(.5,'#2f9a4a'),(.6,'#3fae55'),(.66,'#1d5fd0'),(.75,'#ffffff')])); ball(1.7,ea.m,(-4.4,16.5,-3.2),sub=5); pl=G('#ff9f6a',.5,sss=.1); n=pl.noise(1.2,3,.5,0,co=pl.coord('Object',(.2,.2,4))); pl.set('Base Color',pl.ramp(n,[(.3,'#ff7f5a'),(.6,'#ffd08a')])); ball(1.05,pl.m,(4.5,15.2,-1.4),sub=5); r_=ring(1.75,.16,G('#ffe0b0',.5).m,(4.5,15.2,-1.4),(.5,.35,0)); r_.scale=(1,1,.12)
    [ball(R.uniform(.02,.06),glowm(R.choice(['#ffffff','#bfe0ff','#ffe0c0']),30),(R.uniform(-16,16),R.uniform(17,24),R.uniform(-14,2)),sub=1) for _ in range(420)]
    def rocket(x,y,s,c): cyl(.35*s,1.3*s,G('#f4f6fb',.25,coat=.8).m,(x,y,.6*s),bevel=.05,n=32); cyl(.35*s,.7*s,G(c,.25,coat=.8).m,(x,y,1.6*s),r2=.02,n=32); ball(.14*s,G('#7fe0ff',.05,coat=1).m,(x,y-.33*s,.85*s),sub=3); [box(.08*s,.4*s,.55*s,G(c,.25,coat=.8).m,(x+.42*s*mm.cos(k),y+.42*s*mm.sin(k),.1*s),(0,0,k),bevel=.02) for k in(-1.57,.52,2.6)]
    rocket(-3.9,8.3,1.0,'#ff4a6a'); rocket(5.8,3.6,1.1,'#ffb52e'); rocket(-6.0,-3.4,1.0,'#4fc3ff'); cyl(.03,1.7,ch,(3.8,8.4,.5)); box(1.0,.03,.62,G('#ff4a6a',.6).m,(4.3,8.4,1.05)); 
    area((-9,-6,13),(0,0,0),4,2100,'#f0f2ff'); area((9,0,9),(0,1,0),4,1000,'#ff7ad9'); area((-7,9,8),(0,4,0),4,900,'#4fd8ff'); area((0,-14,6),(0,0,0),6,260,'#ffe8ff'); FG=('#120a30',.0)
for o in bpy.data.objects:
    if o.type=='LIGHT' and o.data.type=='AREA' and o.location.y>5: o.visible_glossy=False
bpy.context.view_layer.update()
from mathutils import Vector
def inside(o): return all(abs(q.x)<W+.75 and abs(q.y)<D+.75 for q in(o.matrix_world@Vector(b) for b in o.bound_box))
if not TOP: [bpy.data.objects.remove(o,do_unlink=True) for o in[o for o in bpy.data.objects if o.type in('MESH','CURVE') and inside(o)]]
if TOP:
    cam((0,0,30),(0,.001,0),50); c=bpy.context.scene.camera; c.rotation_euler=(0,0,0); c.location=(0,0,30); c=c.data; c.type='ORTHO'; c.sensor_fit='VERTICAL'; c.ortho_scale=2*D
    shoot('t_'+MODE,spp=40,w=700,h=1160,mist=(100,16),fog=FG[0],fogs=0,bloom=.03,expo=.04,sat=1.28,con=1.14)
else:
    p=mm.radians(53); L=33.5; tgt=(0,1.7,0); cam((0,tgt[1]-L*mm.cos(p),L*mm.sin(p)),tgt,18/mm.tan(mm.radians(13.5)),fstop=.55,focus=(0,3,0)); c=bpy.context.scene.camera.data; c.sensor_fit='VERTICAL'; c.sensor_height=36
    shoot('s_'+MODE,spp=34,w=1440,h=1440,mist=(35,16),fog=FG[0],fogs=FG[1],bloom=.07 if MODE!='shop' else .05,expo=.04,sat=1.28,con=1.14)
