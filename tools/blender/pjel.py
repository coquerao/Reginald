from plib import *
B=ARG[1]=='C'; TT=ARG[1]=='B'
preset('hall',.55,rot=1.2)
R=random.Random(3)
gold=G('#e9b45c',.16,metal=1).m; brass=G('#c98a3c',.26,metal=1).m
def marble():
    g=G('#f4efe9',.12,coat=.5); n=g.noise(.32,8,.6,1.2); r=g.ramp(n,[(.0,'#f7f3ee'),(.46,'#f3ece6'),(.5,'#a99c98'),(.54,'#f3ece6'),(1,'#fbf8f4')]); n2=g.noise(.9,6,.6,1.8); r2=g.ramp(n2,[(.44,1.0),(.5,.78),(.56,1.0)]); g.set('Base Color',g.mix(1.0,r,r2,'MULTIPLY')); return g.m
def wood(c1,c2,s=(1,8,1)): g=G(c1,.42,coat=.25); n=g.noise(2.4,8,.6,.6,co=g.coord('Object',s)); g.set('Base Color',g.ramp(n,[(.3,c1),(.7,c2)])); g.bump(n,.25,.01); return g.m
# ----- room
wall=G('#1d5450',.7); wm=wall.m; box(30,.3,20,wm,(0,11,6)); wd=wood('#5a2f1c','#8a4e2b',(1,6,1))
for z in(2.1,4.6,7.1,9.6): box(16,1.3,.16,wd,(0,10.1,z),bevel=.03); box(16,.05,.05,gold,(0,9.44,z))
for x in(-6,-2.2,2.2,6): box(.16,1.2,12,wd,(x,10.3,5.5),bevel=.03)
pal=['#ff8fb1','#ffd27a','#9fe0c0','#f7efe4','#c98a5a','#ff6f61','#b9a5ff','#7a3f28']; gm=[G(c,.35,sss=.2,coat=.4).m for c in pal]
for z in(2.2,4.7,7.2):
    x=-7.4
    while x<7.4:
        k=R.random(); m=R.choice(gm); m2=R.choice(gm); y=9.9
        if k<.35: 
            for j in range(R.choice([2,3,4])): cyl(.3,.16,m if j%2 else m2,(x,y,z+.1+j*.17),bevel=.05,n=24)
        elif k<.6: cyl(.42,.5,m,(x,y,z+.25),bevel=.06,n=32); ball(.13,G('#d8142f',.1,coat=1).m,(x,y,z+.62),sub=2); x+=.15
        elif k<.8: cyl(.24,.35,G('#f7efe4',.4).m,(x,y,z+.17),r2=.34,n=24); ball(.36,m,(x,y,z+.5),(1,1,.75),sub=3)
        else: cyl(.26,.75,G('#ffffff',.03,trans=1,ior=1.3).m,(x,y,z+.37),n=24); [ball(.1,m,(x+R.uniform(-.12,.12),y+R.uniform(-.12,.12),z+.1+.1*q),sub=2) for q in range(6)]
        x+=R.uniform(.75,1.05)
for x,z in((-3.6,8.6),(0.4,9.7),(3.9,8.3)): ball(.42,G('#ffd9a0',.3,emit=22,ecol='#ffb765').m,(x,6.4,z)); cyl(.5,.35,brass,(x,6.4,z+.45),r2=.12); tube([(x,6.4,z+.6),(x,6.4,20)],.025,brass); point((x,6.2,z-.6),260,'#ffb765',.4)
for i in range(46): ball(R.uniform(.03,.07),G('#ffd9a0',.3,emit=30,ecol='#ffc27a').m,(R.uniform(-7,7),8.9,R.uniform(1.6,12)),sub=1)
# ----- counter
mb=marble(); box(22,7.4,.5,mb,(0,.6,-1.55),bevel=.09,seg=5); box(22,.16,.14,gold,(0,-3.12,-1.55),bevel=.04)
g=G('#e8476f',.35,coat=.6); box(22,6.9,4,g.m,(0,.7,-3.8)); 
for i in range(23): cyl(.36,3.8,g.m,(-11+i*1.0,-2.75,-3.8),n=24)
# ----- Sir Reginald
def cat(off,rz=0,splat=False,look=(0,0)):
    P=empty(off,(0,0,rz)); fb=hairmat('#34466f',.4); fd=hairmat('#253252',.4); fw=hairmat('#fbf3e8',.08); skin=G('#3f4d70',.8).m; wsk=G('#e9ded0',.8).m; pink=G('#ee8f9d',.35,sss=.4,coat=.3).m
    body=ball(1.75,skin,(0,.5,-1.7),(1.1,.85,1.3),parent=P,sub=5); chest=ball(1.05,wsk,(0,-.42,-1.25),(.95,.75,1.35),parent=P,sub=5)
    H=empty((0,0,1.25),parent=P); hd=ball(1.6,skin,(0,0,0),(1.2,.95,.95),parent=H,sub=5); parts=[(body,46000,.34,fb,.8),(hd,95000,.2,fb,.72),(chest,26000,.38,fw,.8)]
    for sx in(-1,1):
        chk=ball(.75,skin,(sx*1.15,-.35,-.62),(1,.9,.8),parent=H,sub=4); parts.append((chk,24000,.36,fb,.8))
        ear=cyl(.62,1.3,skin,(sx*1.33,.1,1.32),(0,sx*.42,0),r2=.05,n=40,parent=H); parts.append((ear,14000,.13,fd,.75)); cyl(.4,.95,pink,(sx*1.28,-.2,1.24),(.13,sx*.42,0),r2=.03,n=30,parent=H)
        E=empty((sx*.64,-1.28,.17),(0,0,sx*.42),1,H)
        ge=G('#f2b632',.06,coat=1,ior=1.45); t=ge.n('TexCoord'); sp=ge.n('SeparateXYZ'); ge.nt.links.new(t.outputs['Object'],sp.inputs[0]); lx,lz=(-sx*.05+look[0],-.05+look[1])
        dx=ge.math('SUBTRACT',sp.outputs[0],lx); dz=ge.math('SUBTRACT',sp.outputs[2],lz); r2=ge.math('SQRT',ge.math('ADD',ge.math('MULTIPLY',dx,dx),ge.math('MULTIPLY',dz,dz)))
        an=ge.math('ARCTAN2',dz,dx); nz=ge.n('TexNoise'); nz.noise_dimensions='2D'; cb=ge.n('CombineXYZ'); ge.l(ge.math('MULTIPLY',an,9),cb,0); ge.l(r2,cb,1); ge.l(cb,nz,'Vector'); nz.inputs['Scale'].default_value=2.4
        iris=ge.ramp(ge.math('ADD',r2,ge.math('MULTIPLY',nz,.05)),[(.0,'#ffe07a'),(.2,'#f7b52e'),(.33,'#c9741a'),(.4,'#4a2208'),(.44,'#1a0c05')]); el=ge.math('SQRT',ge.math('ADD',ge.math('MULTIPLY',ge.math('MULTIPLY',dx,dx),3.2),ge.math('MULTIPLY',dz,dz)))
        ge.set('Base Color',ge.mix(ge.ramp(el,[(.17,0.),(.19,1.)]),'#050304',iris)); ball(.45,ge.m,(0,0,0),(1,.6,1),parent=E,sub=5)
        ball(.055,G('#ffffff',.3,emit=9).m,(-sx*.05+.11,-.3,.09),parent=E,sub=2)
        vs=[];fs=[];N=40;L=12
        for j in range(L+1):
            t_=PI/2*j/L*.95
            for i in range(N): a=2*PI*i/N; vs.append((.52*math.cos(t_)*math.cos(a),.36*math.cos(t_)*math.sin(a),.52*math.sin(t_)+.0))
        for j in range(L):
            for i in range(N): a=j*N+i;b_=j*N+(i+1)%N; fs.append((a,a+0+(b_-a),b_+N,a+N))
        lid=mesh(vs,fs,skin,(0,-.01,.02),(.05,sx*.2,0),parent=E,smooth=True); parts.append((lid,7000,.07,fd,.8))
        rim=ring(.47,.028,G('#2a2438',.4).m,(0,-.02,0),(PI/2,0,0),parent=E); rim.scale=(1,1,.6)
        mz=ball(.42,wsk,(sx*.29,-1.42,-.46),(1,.8,.76),parent=H,sub=4); parts.append((mz,15000,.12,fw,.75))
        for k in(-1.4,-.5,.4,1.3): tube([(sx*.5,-1.72,-.46+k*.08),(sx*1.35,-1.75,-.4+k*.2),(sx*2.2,-1.4,-.62+k*.36)],1,G('#ffffff',.3).m,H,smooth=True,radii=[.014,.011,.003])
        paw=ball(.56,skin,(sx*1.35,-1.45,-1.42),(.9,1.15,.72),parent=P,sub=4); parts.append((paw,15000,.16,fb,.85)); arm=ball(.62,skin,(sx*1.5,-.6,-1.4),(.8,1.4,1.15),parent=P,sub=4); parts.append((arm,17000,.28,fb,.85))
    chin=ball(.36,wsk,(0,-1.27,-.8),(1.1,.8,.7),parent=H,sub=4); parts.append((chin,8000,.16,fw,.8))
    sub(ball(.15,pink,(0,-1.77,-.2),(1.3,.7,.85),parent=H,sub=3),1); tube([(0,-1.8,-.3),(0,-1.79,-.52)],.018,G('#3a2030',.5).m,H); tube([(-.4,-1.66,-.86),(-.2,-1.76,-.7),(0,-1.79,-.6),(.2,-1.76,-.7),(.4,-1.66,-.86)],.024,G('#3a2030',.5).m,H,smooth=True)
    ring(.56,.045,gold,(.66,-1.62,.17),(PI/2,0,.36),parent=H); cyl(.55,.004,G('#ffffff',.02,alpha=.06).m,(.66,-1.62,.17),(PI/2,0,.36),parent=H)
    for i in range(17):
        t_=i/16; x=1.18+.35*math.sin(t_*2.6); ring(.05,.013,gold,(x,-1.5-.05*math.sin(t_*3),.1-1.5*t_),(PI/2*(i%2),0,.4+PI/2*(i%2)),parent=H,n=14)
    sat=G('#b80f3f',.32,sheen=.5,coat=.2); n=sat.noise(60,2); sat.bump(n,.1,.004)
    for sx in(-1,1):
        q=sub(hull([(0,-1.5,-.98),(0,-1.25,-.82),(sx*.5,-1.62,-.72),(sx*.86,-1.55,-.5),(sx*.86,-1.55,-1.36),(sx*.5,-1.62,-1.16),(sx*.8,-1.1,-.6),(sx*.8,-1.1,-1.2)],sat.m,parent=H,bevel=.06),2)
        for p in q.data.polygons: p.use_smooth=True
    ball(.19,sat.m,(0,-1.62,-.95),(1,.8,1.1),parent=H)
    bpy.context.view_layer.update(); ctr=np.array(P.matrix_world.translation)+np.array([0,0,1.25]); my=np.array(H.matrix_world.translation)
    def cmb(p,N):   # brush out from the nose, then down
        o=p-(my+np.array([0,-1.5,-.1])); o/=np.linalg.norm(o,axis=1,keepdims=True)+1e-6; return o*.9+np.array([0,.15,-.75])
    for i,(o,n,l,m,ly) in enumerate(parts): fur(o,int(n*(1 if Q>.7 else .75)),l,m,cmb,ly,rad=.0085 if l>.1 else .006,seed=i,clump=.22)
    return P,H
jl=G('#ff3f7f' if not TT else '#3fe0b8',.03,trans=1,ior=1.33,coat=.3); jl.absorb('#ff2a6e' if not TT else '#14d6a4',.62 if not TT else .8); JM=jl.m
def strawberry(p,s=1,rot=(0,0,0)):
    e=empty(p,rot,s); g=G('#e0142c',.18,sss=.25,coat=.8); vs=[];fs=[];N=28;K=14
    for j in range(K+1):
        t=j/K; r=.34*math.sin(PI*min(1,t*.93+.05))**.75*(1-.35*t)
        for i in range(N): vs.append((r*math.cos(2*PI*i/N),r*math.sin(2*PI*i/N),.4-.85*t))
    for j in range(K):
        for i in range(N): a=j*N+i;b=j*N+(i+1)%N; fs.append((a,a+N,b+N,b))
    sub(mesh(vs,fs,g.m,parent=e,smooth=True),1); sd=G('#f7d27a',.4).m
    for i in range(46):
        t=.12+.8*(i/46); a=i*2.4; r=.34*math.sin(PI*min(1,t*.93+.05))**.75*(1-.35*t); ball(.022,sd,(r*math.cos(a),r*math.sin(a),.4-.85*t),(.7,.7,1.3),parent=e,sub=1)
    lf=G('#4f9e3a',.5,sss=.1).m
    for i in range(7): a=i*.9; hull([(0,0,.4),(.12*math.cos(a+.5),.12*math.sin(a+.5),.44),(.12*math.cos(a-.5),.12*math.sin(a-.5),.44),(.36*math.cos(a),.36*math.sin(a),.4+.06*(i%2))],lf,parent=e)
    tube([(0,0,.4),(.03,0,.6)],.025,lf,e)
def cream(p,s=1):
    e=empty(p,scale=s); g=G('#fff6e6',.4,sss=.5,coat=.15).m; pts=[];rad=[]
    for i in range(150): t=i/149; a=t*2*PI*3.4; r=.34*(1-t)**.8; pts.append((r*math.cos(a),r*math.sin(a),.1+.62*t)); rad.append(.17*(1-t)**.6+.012)
    tube(pts,1,g,e,radii=rad,res=8)
    for k in range(7):
        pp=[]; rr=[]
        for i in range(110): t=i/109; a=t*2*PI*3.4; r=.34*(1-t)**.8; w=.17*(1-t)**.6*.82; b=k*2*PI/7+a*.4; pp.append(((r+w*math.cos(b))*math.cos(a),(r+w*math.cos(b))*math.sin(a),.1+.62*t+w*math.sin(b))); rr.append(w*.33+.004)
        tube(pp,1,g,e,radii=rr,res=4)
def dish(p,s=1):
    e=empty(p,scale=s); m=G('#fdfbf7',.06,coat=1).m; vs=[];fs=[];N=80; prof=[(0,.05),(.7,.05),(.8,.07),(1.18,.16),(1.24,.185),(1.24,.165),(.8,.02),(.62,0),(0,0)]
    for r,z in prof:
        for i in range(N): vs.append((r*math.cos(2*PI*i/N),r*math.sin(2*PI*i/N),z))
    for j in range(len(prof)-1):
        for i in range(N): a=j*N+i;b=j*N+(i+1)%N; fs.append((a,a+N,b+N,b))
    mesh(vs,fs,m,parent=e,smooth=True); ring(1.22,.018,gold,(0,0,.185),parent=e); ring(.86,.008,gold,(0,0,.085),parent=e); return e
def macaron(p,c,rot=(0,0,0),s=1):
    e=empty(p,rot,s); g=G(c,.55,sss=.2); g.bump(g.noise(26,4),.12,.01)
    for z,k in((.17,1),(-.02,-1)): ball(.32,g.m,(0,0,z),(1,1,.42),parent=e,sub=4); r=[(.315+.018*R.random())for _ in range(40)]; tube([(r[i]*math.cos(2*PI*i/40),r[i]*math.sin(2*PI*i/40),z-.05*k) for i in range(40)],.035,g.m,e,closed=True)
    cyl(.29,.09,G('#fff3df',.4,sss=.4).m,(0,0,.075),parent=e)
def jface(o,n,up,s=1,mood=1):
    n=V(n).normalized(); u=V(up)-n*V(up).dot(n); u.normalize(); r=u.cross(n); e=empty(o,Matrix((r,u,n)).transposed().to_euler(),s); k=G('#2a0a16',.08,coat=1).m
    for sx in(-1,1): ball(.115,k,(sx*.3,.05,.0),(1,1.25,.45),parent=e); ball(.035,G('#fff',.3,emit=6).m if 0 else G('#ffffff',.3,emit=6).m,(sx*.3+.035,.11,.045),parent=e,sub=2); ball(.09,G('#ff8fa8',.4,emit=.3,ecol='#ff5d86').m,(sx*.5,-.13,-.01),(1,.62,.3),parent=e)
    if mood: tube([(.13*t,-.1-.07*(1-t*t)+.02,.02) for t in[-1+i/6 for i in range(13)]],.022,k,e)
    else: ball(.09,k,(0,-.13,0),(.9,1.2,.4),parent=e)
if not B:
    P,H=cat((.15,3.6,2.1),rz=.0 if not TT else -.14,look=(.0,-.13) if not TT else (.06,-.1)); 
    # the slicer: brass hoop holding a sheet of light
    hz=1.75; hoop=2.25; ring(hoop,.11,brass,(0,-.2,hz),n=128); ring(hoop,.035,G('#bff6ff',.2,emit=9,ecol='#7feaff').m,(0,-.2,hz+.115),n=128); ring(hoop-.12,.02,G('#bff6ff',.2,emit=14,ecol='#7feaff').m,(0,-.2,hz),n=128)
    for a in(.62,2.52,3.9,5.52):
        x,y=hoop*math.cos(a),-.2+hoop*math.sin(a); tube([(x,y,hz),(x*1.06,y*1.04,hz-1.2),(x*.98,y,-1.0),(x*1.08,y*1.06,-1.28)],.085,brass,smooth=True); ball(.17,brass,(x,y,hz)); ball(.16,gold,(x*1.08,y*1.06,-1.2),(1.2,1.2,.6))
    sh=G('#a8f1ff',.05,alpha=.10,emit=.5,ecol='#8ff0ff'); s_=cyl(hoop,.008,sh.m,(0,-.2,hz),n=128); s_.visible_shadow=False
    gl=G('#a8f1ff',.2,emit=2.2,ecol='#7feaff',alpha=.6).m
    for i in range(-5,6):
        x=i*.4; h=math.sqrt(max(0,hoop**2-x*x))*.985
        for q in([(x,-.2-h,hz+.006),(x,-.2+h,hz+.006)],[(-h,-.2+x,hz+.006),(h,-.2+x,hz+.006)]): t=tube(q,.0055,gl); t.visible_shadow=False
    Rm=V((1,1,1)).normalized().rotation_difference(V((0,0,1))).to_matrix(); Rm=Matrix.Rotation(PI/6+.30,3,'Z')@Rm; r=1.62 if not TT else 2.3; Rm=Rm if not TT else Matrix.Rotation(.32,3,'Z'); c=V((0,-.2,hz)); vs=[Rm@v+c for v in solid('tetra' if TT else 'cube',r)]; hull(vs,JM,bevel=.13,seg=6)
    for i in range(34):
        q=V((R.gauss(0,1),R.gauss(0,1),R.gauss(0,1))).normalized()*R.uniform(.1,.78); ball(R.uniform(.012,.04),G('#ffffff',.0,trans=1,ior=.76).m,c+q,sub=2)
    sec=[p for p in section(vs,hz)]; n6=len(sec); m=sum(sec,V())/n6; tube([m+(p-m)*1.012 for p in sec],.032,G('#ffffff',.2,emit=15,ecol='#e8fdff').m,closed=True)
    tg=[m+(p-m)*(1.05 if TT else 1.27)+V((0,0,.02)) for p in sec]; 
    for i in range(n6):
        a,b=tg[i],tg[(i+1)%n6]
        for k in range(7): u=(k+.18)/7; w=(k+.82)/7; tube([a.lerp(b,u),a.lerp(b,w)],.02,G('#ffd84a',.3,emit=9,ecol='#ffc21f').m)
    # smiling facet: the upper face most toward camera
    fn=max([(Rm@V(x)).normalized() for x in(((1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0),(0,0,-1)) if not TT else ((-1,-1,-1),(-1,1,1),(1,-1,1),(1,1,-1)))],key=lambda x:x.dot(V((0,-.75,.55)) if not TT else V((-.6,-.7,.4)))); jface(c+fn*((r/math.sqrt(3) if not TT else r/3)+.01)+(V((0,0,.25)) if TT else V()),fn,(0,0,1),1.25)
    for i in range(20): a=R.random()*6.28; d=R.uniform(1.7,2.6); ball(R.uniform(.012,.035),G('#dffbff',.2,emit=14,ecol='#9ff3ff').m,(d*math.cos(a),-.2+d*math.sin(a),hz+R.uniform(-.7,1.6)),sub=1)
    dish((-.05,-2.2,-1.3),.92); q=G('#ff3f7f',.03,trans=1,ior=1.33,coat=.3); q.absorb('#ff2a6e',.9)
    # finished dessert: hexagonal slab
    hx=[(.52*math.cos(PI/3*i+.2),.52*math.sin(PI/3*i+.2)) for i in range(6)] if not TT else [(-.52,-.4),(.4,-.52),(.52,.4),(-.4,.52)]; hull([(-.05+x,-2.2+y,z) for x,y in hx for z in(-1.24,-.86)],q.m,bevel=.06,seg=5); cream((-.05,-2.2,-.92),.62); strawberry((.0,-2.3,-.36),.55,(.3,.25,0))
    macaron((-1.75,-2.35,-1.17),'#ff9ebb',(0,0,0),1.0); macaron((-1.62,-2.2,-.86),'#9fdcc0',(.12,.1,0),1.0); macaron((-2.25,-1.9,-1.0),'#ffd27a',(1.25,0,.5),.95); strawberry((1.75,-2.3,-1.12),.75,(1.35,.2,.7)); strawberry((2.3,-1.85,-1.08),.68,(1.5,0,-.6)); macaron((1.35,-2.75,-1.17),'#c9a5f0',(0,0,0),.8)
    for i in range(120): a=R.uniform(-3,3); ball(R.uniform(.008,.018),G('#ffffff',.6).m if i<2 else bpy.data.materials[-1],(a,R.uniform(-3,-1),-1.29),sub=1)
    point((0,-.4,hz+.2),40,'#9ff3ff',.5); area((-5.5,-7,8.5),(0,0,1.5),3.2,900,'#ffe6c4'); area((6,-2.5,6.5),(0,1,2),2.4,620,'#ff9fc0'); area((-6,6,8),(0,3,3),3,700,'#8fd8ff'); area((0,-9,2.2),(0,0,1),4,130,'#fff2e0')
    cam((0,-13.4,8.0),(0,.75,1.62),50,fstop=.42,focus=(0,-1.2,1.75)); shoot('jelB' if TT else 'jelA',mist=(14,16),fog='#6a3a2a',fogs=.14,bloom=.055,expo=.02,sat=1.36,con=1.2,warm=(1.03,1,.97))
else:
    P,H=cat((0,.2,.75),look=(0,-.06)); J=G('#ff3f7f',.05,trans=.75,sss=.3,ior=1.33,coat=1); J.absorb('#ff2a6e',.5); vs=[];fs=[];N=128;Kk=22; drip=[0]*N
    for a0,l,w in[(3.6,1.05,.12),(4.05,.5,.11),(4.55,.28,.12),(5.25,.62,.12),(5.75,1.2,.13),(.7,.6,.2),(2.3,.8,.2)]:
        for i in range(N): d=(2*PI*i/N-a0+PI)%(2*PI)-PI; drip[i]=max(drip[i],l*math.exp(-(d/w)**4))
    for j in range(Kk+1):
        t=j/Kk
        for i in range(N):
            a=2*PI*i/N; u=min(1,t*1.18); rr=1.08*math.sin(u*PI/2)+.06*math.cos(5*a)*t; z=1.28+.95*math.cos(u*PI/2)-.42*max(0,t-.8)/.2-drip[i]*max(0,t-.7)/.3; y=.95*rr*math.sin(a); push=1+.27*max(0,t-.72)/.28*(1.0+.35*(drip[i]>.3)); vs.append((rr*math.cos(a)*push,y*push,z))
    for j in range(Kk):
        for i in range(N): a=j*N+i;b=j*N+(i+1)%N; fs.append((a,a+N,b+N,b))
    o=mesh(vs,fs,J.m,parent=H,smooth=True); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.2; m.offset=1; sub(o,1); bpy.context.view_layer.update(); jface(H.matrix_world@V((0,-1.18,1.8)),(0,-1,.42),(0,0,1),1.25,1)
    dish((0,-2.35,-1.3),1.05)
    for p,s in[((-1.9,-2.3,-1.27),.2),((2.0,-2.4,-1.27),.26),((-2.4,-1.8,-1.27),.13),((.35,-2.5,-1.16),.17),((-.3,-2.1,-1.17),.1)]: ball(s,J.m,p,(1.25,1.1,.5))
    strawberry((1.5,-2.75,-1.12),.7,(1.4,.2,.9)); macaron((-1.55,-2.85,-1.17),'#9fdcc0',(0,0,0),.95)
    area((-5,-7,7.5),(0,0,1.5),3,850,'#ffe6c4'); area((5.5,-3,5.5),(0,0,1.5),2.2,560,'#ff9fc0'); area((-5,5,7),(0,0,2.5),3,900,'#8fd8ff'); area((4,5,6),(0,0,2.5),2,500,'#ffd08a'); area((0,-9,1.5),(0,0,1),4,150,'#fff2e0')
    cam((0,-13.5,2.9),(0,0,1.25),52,fstop=.45,focus=(0,-1.5,1.7)); shoot('jelC',mist=(12,16),fog='#6a3a2a',fogs=.12,bloom=.08,expo=.15,sat=1.36,con=1.2,warm=(1.03,1,.97))
