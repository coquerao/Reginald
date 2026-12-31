# Everything he can wear. The cat itself is only a cut-out here (holdout), so each picture fits over any of his faces.
def hold(o):
    o.is_holdout=True
    for c in o.children: hold(c)
for o in list(bpy.data.objects):
    if o.type=='MESH': o.is_holdout=True
I_=MODE[3:]; g=lambda c,r=.35,**k: G(c,r,**k).m; HT=1.62; ds={}
def disc(r,h,m,z,r2=None,y=0,rx=0,**k): return cyl(r,h,m,(0,y,z),(rx,0,0),r2=r2,n=72,parent=H,**k)
felt=lambda c: G(c,.8,sheen=.6).m
if I_=='monocle':
    ring(.56,.045,gold,(.66,-1.62,.17),(PI/2,0,.36),parent=H); cyl(.55,.004,G('#ffffff',.02,alpha=.06).m,(.66,-1.62,.17),(PI/2,0,.36),parent=H)
    for i in range(17): t_=i/16; x=1.18+.35*math.sin(t_*2.6); ring(.05,.013,gold,(x,-1.5-.05*math.sin(t_*3),.1-1.5*t_),(PI/2*(i%2),0,.4+PI/2*(i%2)),parent=H,n=14)
if I_ in('bow','bigbow'):
    s_=1 if I_=='bow' else 1.75; sat=G('#b80f3f',.32,sheen=.5,coat=.2); sat.bump(sat.noise(60,2),.1,.004); z0=-1.16 if I_=='bow' else -1.28
    for sx in(-1,1):
        q=sub(hull([(0,-1.62,z0-.12*s_),(0,-1.5,z0+.12*s_),(sx*.5*s_,-1.78,z0+.22*s_),(sx*.86*s_,-1.74,z0+.43*s_),(sx*.86*s_,-1.74,z0-.43*s_),(sx*.5*s_,-1.78,z0-.22*s_),(sx*.8*s_,-1.5,z0+.3*s_),(sx*.8*s_,-1.5,z0-.3*s_)],sat.m,parent=H,bevel=.06),2)
        for p in q.data.polygons: p.use_smooth=True
    ball(.19*s_,sat.m,(0,-1.80,z0),(1,.8,1.1),parent=H)
    if I_=='bigbow': [ball(.09,g('#ffffff'),(sx*x,-1.93,z0+z),(1,.4,1),parent=H,sub=3) for sx in(-1,1) for x,z in((.7,.25),(.72,-.3),(1.15,.05),(1.3,.5),(1.3,-.45))]
if I_=='tie':
    a=G('#1f4fd0',.35,sheen=.4,coat=.2).m; sub(hull([(x,-1.72,z) for x,z in((-.17,-.95),(.17,-.95),(.12,-1.2),(-.12,-1.2))]+[(x,-1.6,z) for x,z in((-.15,-.95),(.15,-.95),(.1,-1.2),(-.1,-1.2))],a,parent=H,bevel=.03),1); sub(hull([(x,y,z) for y in(-1.72,-1.62) for x,z in((-.1,-1.2),(.1,-1.2),(.3,-2.1),(0,-2.4),(-.3,-2.1))],a,parent=H,bevel=.03),1)
    for i in range(5): ball(.09,g('#ffd23f'),((-.1,.1,-.08,.1,0)[i],-1.745,-1.38-i*.19),(1,.3,1),parent=H,sub=3)
if I_=='pearls': [ball(.13,g('#fff3ea',.12,coat=1),(1.05*math.sin(a),-1.0-.78*math.cos(a)*.95,-1.12-.42*math.cos(a)),parent=H,sub=4) for a in[(i-9)*.165 for i in range(19)]]
if I_=='chain':
    [ring(.12,.045,gold,(1.05*math.sin(a),-1.0-.8*math.cos(a),-1.1-.5*math.cos(a)),(PI/2 if i%2 else .4,a,0),parent=H,n=20) for i,a in enumerate([(i-11)*.135 for i in range(23)])]; cyl(.42,.1,gold,(0,-1.86,-1.95),(PI/2,0,0),n=60,parent=H,bevel=.03); [ball(.075,g('#ffffff',.1,coat=1),(.3*math.cos(a),-1.93,-1.95+.3*math.sin(a)),parent=H,sub=2) for a in[k*PI/6 for k in range(12)]]; ball(.14,g('#e0243c',.05,coat=1),(0,-1.93,-1.95),(1,.6,1),parent=H)
if I_=='scarf':
    w1,w2=felt('#e23b3b'),felt('#fff2dc')
    for i in range(22): a=(i-10.5)*.135; ball(.3,w1 if i//2%2 else w2,(1.18*math.sin(a),-.95-.78*math.cos(a),-1.14-.12*math.cos(a)),(.62,.8,.95),(0,0,0),parent=H,sub=4)
    for i in range(7): ball(.3,w1 if i//2%2 else w2,(.62+.03*i,-1.76,-1.35-.16*i),(1,.42,.55),parent=H,sub=4)
if I_=='bib':
    q=sub(hull([(x,y,z) for y in(-1.74,-1.68) for x,z in((-.55,-.95),(.55,-.95),(.85,-1.4),(.75,-2.0),(.35,-2.35),(-.35,-2.35),(-.75,-2.0),(-.85,-1.4))],g('#fffaf0',.7),parent=H,bevel=.05),2); [ball(r_,g(c,.2,coat=.8),(x,-1.80,z),(1,.25,.8),parent=H,sub=3) for x,z,r_,c in((-.35,-1.45,.16,'#d8142f'),(.3,-1.7,.12,'#6b3a1c'),(.1,-1.35,.07,'#d8142f'),(-.1,-2.0,.13,'#f0a020'),(.5,-1.3,.08,'#6b3a1c'))]
if I_=='tophat': b=felt('#241c2e'); disc(1.05,.08,b,HT-.08,bevel=.03); disc(.68,1.2,b,HT+.52,r2=.76,bevel=.05); disc(.70,.24,g('#c2183c',.4,sheen=.4),HT+.08)
if I_=='chef':
    w=felt('#fffaf2'); disc(.74,.55,w,HT+.18,r2=.8,bevel=.04); [ball(.46,w,(.55*math.cos(a),.42*math.sin(a),HT+.72),(1,1,.86),parent=H,sub=5) for a in[k*PI/3.5 for k in range(7)]]; ball(.7,w,(0,0,HT+.88),(1,1,.75),parent=H,sub=5)
if I_=='crown':
    disc(.80,.42,gold,HT+.1,r2=.88,bevel=.02)
    for k in range(9): a=k*2*PI/9+.17; cyl(.17,.5,gold,(.84*math.cos(a),.84*math.sin(a),HT+.52),r2=.02,n=4,parent=H,smooth=False); ball(.09,g(('#e0243c','#2a7fff','#26b36a')[k%3],.05,coat=1),(.88*math.cos(a),.88*math.sin(a),HT+.1),parent=H,sub=3); ball(.08,gold,(.84*math.cos(a),.84*math.sin(a),HT+.8),parent=H,sub=3)
if I_=='party':
    m=G('#ff4fa0',.4); n=m.noise(3,2,.5); cyl(.72,1.7,m.m,(0,0,HT+.72),r2=.02,n=60,parent=H); [ball(.1,g(c),(r_*math.cos(a),r_*math.sin(a),HT+z),(1,1,1),parent=H,sub=3) for a,z,r_,c in((-1.6,.2,.62,'#ffe27a'),(-1.1,.6,.47,'#7fe0ff'),(-2.0,.65,.45,'#ffffff'),(-1.5,.95,.33,'#ffe27a'),(-.7,.25,.61,'#ffffff'),(-2.4,.2,.62,'#7fe0ff'),(-1.8,1.25,.2,'#ffffff'))]; ball(.24,felt('#ffe27a'),(0,0,HT+1.6),parent=H,sub=4)
if I_=='cowboy':
    b=felt('#8a5428'); o=ball(1.55,b,(0,0,HT-.05),(1.12,.72,.07),parent=H,sub=5); [ball(.42,b,(sx*1.45,-.05,HT+.14),(.75,1.4,.4),(0,-sx*.6,0),parent=H,sub=4) for sx in(-1,1)]; ball(.78,b,(0,0,HT+.4),(1,.9,.95),parent=H,sub=5); ball(.3,felt('#6e4020'),(0,-.25,HT+1.05),(1.3,1.2,.5),parent=H,sub=4); disc(.76,.18,g('#3a1f10',.5),HT+.12); ball(.17,gold,(0,-.76,HT+.14),(1,.4,1),parent=H,sub=3)
if I_=='wizard':
    b=G('#3b2a9a',.75,sheen=.5).m; disc(1.2,.08,b,HT-.06,bevel=.03); [cyl(r1,.62,b,(x,0,HT+z),(0,t_,0),r2=r2,n=60,parent=H) for r1,r2,x,z,t_ in((.78,.52,0,.25,0),(.52,.3,.06,.82,.2),(.3,.12,.26,1.32,.55),(.13,.02,.6,1.62,1.1))]
    for a,z,r_ in((-1.7,.1,.76),(-1.1,.45,.62),(-2.2,.5,.6),(-1.5,.9,.45)): cyl(.12,.04,g('#ffe27a',.3,emit=.6,ecol='#ffd23f'),(r_*math.cos(a),r_*math.sin(a),HT+z),(PI/2-.2,0,a+PI/2),n=5,parent=H,smooth=False)
if I_=='propeller':
    cs=('#ff4a3a','#ffd23f','#2a8fff','#36c06a'); ball(.86,g(cs[0],.5),(0,0,HT-.12),(1,1,.72),parent=H,sub=5); [ball(.872,g(cs[1+k%3],.5),(0,0,HT-.12),(.42,1,.72),(0,0,k*PI/3+.4),parent=H,sub=5) for k in range(3)]; cyl(.05,.35,gold,(0,0,HT+.62),parent=H); [ball(.42,g(c,.3,coat=.6),(sx*.42,0,HT+.8),(1,.3,.1),(.5*sx,0,.15),parent=H,sub=4) for sx,c in((-1,'#ff4a3a'),(1,'#ffd23f'))]; ball(.1,gold,(0,0,HT+.82),parent=H)
if I_=='banana':
    y=g('#ffd93a',.45,sss=.2); [tube([(0,0,HT+.35),(.55*math.cos(a),.55*math.sin(a),HT+.42),(.98*math.cos(a),.98*math.sin(a),HT+.02),(1.06*math.cos(a),1.06*math.sin(a),HT-.45)],1,y,H,smooth=True,radii=[.2,.27,.24,.1]) for a in(-2.5,-1.0,.5,2.0)]; cyl(.16,.42,y,(0,0,HT+.6),r2=.1,parent=H); ball(.11,g('#5a3a14'),(0,0,HT+.84),(1,1,.5),parent=H,sub=3)
if I_=='flower':
    [ball(.36,g('#ff7fb0',.5,sss=.3),(.95+.36*math.cos(a),-.95+.0,HT-.28+.36*math.sin(a)),(1,.35,1),parent=H,sub=4) for a in[k*2*PI/6 for k in range(6)]]; ball(.24,g('#ffd23f',.6),(.95,-1.1,HT-.28),(1,.6,1),parent=H,sub=4)
if I_=='helmet': cyl(2.02,.01,G('#ffffff',.02,alpha=.05).m,(0,-2.1,.35),(PI/2,0,0),n=80,parent=H); ring(1.98,.09,g('#f0f4fa',.2,coat=1),(0,-1.95,.35),(PI/2,0,0),parent=H,n=96); [ball(.2,g('#ff4a3a',.3,coat=1),(sx*2.0,-1.8,.2),(.6,1,1),parent=H) for sx in(-1,1)]; tube([(-1.35,-2.12,1.15),(-1.0,-2.14,1.5),(-.5,-2.14,1.76)],.05,g('#ffffff',.2,emit=2),H,smooth=True)
if I_ in('shades','heart','nerd','star3'):
    for sx in(-1,1):
        x=sx*.66
        if I_=='shades': sub(hull([(x+a,-1.80+d,.2+b) for d in(0,.07) for a,b in((-.52,.3),(.52,.3),(.44,-.2),(.15,-.36),(-.25,-.36),(-.48,-.12))],g('#101018',.05,coat=1),parent=H,bevel=.05),2); box(.7,.02,.05,g('#7fa8ff',.05,emit=.6,ecol='#7fa8ff'),(x-.05,-1.83,.36),(0,.35,0),parent=H)
        if I_=='heart': m=g('#ff3f7f',.05,coat=1); [ball(.36,m,(x+k*.24,-1.8,.36),(1,.25,1),parent=H,sub=5) for k in(-1,1)]; hull([(x-.56,-1.84,.28),(x+.56,-1.84,.28),(x,-1.84,-.34),(x-.56,-1.76,.28),(x+.56,-1.76,.28),(x,-1.76,-.34)],m,parent=H,bevel=.05)
        if I_=='nerd': ring(.55,.085,g('#1a1420',.3,coat=.8),(x,-1.78,.18),(PI/2,0,sx*.25),parent=H,n=64); cyl(.54,.004,G('#bfe6ff',.02,alpha=.12).m,(x,-1.78,.18),(PI/2,0,sx*.25),parent=H)
        if I_=='star3': [cyl(.62,.07,g('#ffd23f',.1,coat=1),(x,-1.8,.2),(PI/2,0,0),n=5,parent=H,smooth=False),cyl(.42,.09,g('#7a3cff',.05,coat=1),(x,-1.82,.2),(PI/2,0,0),n=5,parent=H,smooth=False)]
    tube([(-.2,-1.82,.3),(0,-1.86,.36),(.2,-1.82,.3)],.05,g('#101018' if I_!='heart' else '#ff3f7f',.2,coat=1),H,smooth=True)
    if I_=='nerd': box(.2,.05,.3,g('#fffaf0',.7),(0,-1.88,.32),(0,.1,0),parent=H,bevel=.02)
if I_=='patch': ball(.5,g('#17131c',.6),(-.66,-1.5,.18),(1,.5,1),parent=H,sub=5); tube([(-1.75,-.7,.35),(-.9,-1.5,.55),(.2,-1.62,.9),(1.2,-1.0,1.3)],.05,g('#17131c',.6),H,smooth=True); ball(.09,g('#ffffff'),(-.66,-1.78,.24),(1,.3,.85),parent=H); 
if I_ in('mousta','handle','clown','beard'):
    m=felt('#2a1a14' if I_!='handle' else '#7a3f1c')
    if I_=='mousta': [tube([(0,-1.86,-.36),(sx*.35,-1.88,-.36),(sx*.72,-1.82,-.50)],1,m,H,smooth=True,radii=[.13,.15,.03]) for sx in(-1,1)]
    if I_=='handle': [tube([(0,-1.86,-.38),(sx*.4,-1.9,-.48),(sx*.85,-1.86,-.42),(sx*1.12,-1.82,-.14),(sx*.95,-1.84,.02)],1,m,H,smooth=True,radii=[.12,.16,.1,.05,.02]) for sx in(-1,1)]
    if I_=='clown': ball(.3,g('#ff2a2a',.25,coat=1),(0,-1.98,-.2),parent=H,sub=5)
    if I_=='beard': w=felt('#fbf6ee'); [ball(.26+.12*R_,w,(math.sin(a)*r_,-1.72-.12*math.cos(a),-1.05-.32*k-(1-abs(math.sin(a)))*.3),(1,.6,1),parent=H,sub=4) for k,r_,R_ in((0,.72,.4),(1,.55,.6),(2,.32,.5),(3,.1,.2)) for a in[(i-3)*.42 for i in range(7)]]
if I_=='blush': [ball(.3,G('#ff5a7a',.8,alpha=.55).m,(sx*1.12,-1.62,-.28),(1,.2,.62),parent=H,sub=4) for sx in(-1,1)]
