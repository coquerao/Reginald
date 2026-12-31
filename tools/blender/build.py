from lib import *
import lib
# ---------- Pocket Sun
KINDS=[('tetra',.34,'#7fe3c4'),('cube',.42,'#ff6f91'),('octa',.52,'#59b7ff'),('dodeca',.62,'#ffc93c'),('icosa',.8,'#ff8a3d')]
def candy(c): return M(c,.22,sss=.25,coat=.6)
def cluster(parent,seed=3,n=58,view=(0,-1,.15),gap=.62,core=1.05):
    rnd=random.Random(seed); view=V(view).normalized(); P=[]
    w=[16,15,12,9,5]; ks=[k for k,c in enumerate(w) for _ in range(c)][:n]; rnd.shuffle(ks)
    for k in ks:
        while True:
            d=V((rnd.gauss(0,1),rnd.gauss(0,1),rnd.gauss(0,1))).normalized()
            if d.dot(view)<math.cos(gap): break
        P.append([d*(1.8+rnd.random()*1.6),k])
    R=lambda k:KINDS[k][1]*.86
    for it in range(400):
        for p in P: p[0]-=p[0].normalized()*.02
        for _ in range(3):
            for i,a in enumerate(P):
                for b in P[i+1:]:
                    d=a[0]-b[0]; m=R(a[1])+R(b[1]); l=d.length
                    if l<m and l>1e-6: d*=((m-l)/l/2); a[0]+=d; b[0]-=d
                l=a[0].length; m=core+R(a[1])*.92
                if l<m: a[0]*=m/l
                u=a[0].normalized(); g=gap+.12
                if u.dot(view)>math.cos(g):
                    t=(u-view*u.dot(view)).normalized(); a[0]=(view*math.cos(g)+t*math.sin(g))*a[0].length
    for p,k in P:
        kd,r,c=KINDS[k]; hull(solid(kd,r),candy(c),p,[rnd.random()*6 for _ in range(3)],1,parent,bevel=r*.07)
    ball(core,M('#ff9a00',.6,emit=.3,ecol='#ff9000'),parent=parent); face(parent,(0,0,0),view,core,1.05)
    return P
# ---------- Jelly
def section(vs,z):
    from itertools import combinations
    import numpy as np
    bm=bmesh.new(); [bm.verts.new(v) for v in vs]; r=bmesh.ops.convex_hull(bm,input=bm.verts)
    bmesh.ops.dissolve_limit(bm,angle_limit=.02,verts=bm.verts,edges=bm.edges); pts=[]
    for e in bm.edges:
        a,b=e.verts[0].co,e.verts[1].co
        if (a.z-z)*(b.z-z)<0: t=(z-a.z)/(b.z-a.z); pts.append(a.lerp(b,t))
    bm.free(); c=sum(pts,V())/len(pts); return sorted(pts,key=lambda p:math.atan2(p.y-c.y,p.x-c.x))
def jelly(kind,r,R,col,vol,loc,parent=None,z=0,line='#ffffff',bev=.1,glow=3):
    vs=[R@v+V(loc) for v in solid(kind,r)]
    hull(vs,M(col,.04,trans=1,ior=1.22,vol=vol),parent=parent,bevel=bev,seg=4)
    s=section(vs,z)
    return s
def plate(loc,parent=None,s=1,col='#ffffff'):
    e=empty(loc,scale=s,parent=parent); m=M(col,.12,coat=1)
    cyl(.55,.08,m,(0,0,.04),parent=e,bevel=.02); cyl(.55,.09,m,(0,0,.12),r2=1.05,parent=e); ring(1.05,.035,m,(0,0,.17),parent=e); return e
# ---------- Snail
def house(p,mat,w=.5,d=.45,h=.45,roof='#e2543e',rz=0,lit=0,parent=None,tall=1):
    e=empty(p,(0,0,rz),1,parent); h*=tall
    box(w,d,h,M(mat,.7),(0,0,h/2),parent=e,bevel=.02)
    o=.07; hull([(-w/2-o,-d/2-o,h),(w/2+o,-d/2-o,h),(-w/2-o,d/2+o,h),(w/2+o,d/2+o,h),(-w/2-o,0,h+.34),(w/2+o,0,h+.34)],M(roof,.6),parent=e,bevel=.025)
    wm=M('#ffe9a8',.3,emit=4 if lit else .15,ecol='#ffc45e'); dm=M('#5b3a2e',.6)
    box(.12,.02,.2,dm,(0,-d/2-.005,.1),parent=e)
    for k in range(int(tall+.5)):
        for x in(-w*.3,w*.3): box(.1,.02,.11,wm,(x,-d/2-.005,.27+k*.36),parent=e); box(.02,.1,.11,wm,(w/2*(1 if x>0 else -1)+(.005 if x>0 else -.005),0,.27+k*.36),parent=e)
    box(.08,.08,.2,M('#c9beb0',.8),(w*.25,d*.2,h+.28),parent=e)
    return e
def tree(p,s=1,kind=0,parent=None,c='#3fa35b'):
    e=empty(p,scale=s,parent=parent); cyl(.05,.3,M('#8a5a3c',.8),(0,0,.12),parent=e,n=12)
    if kind: 
        for i,(r,z) in enumerate([(.26,.35),(.2,.55),(.13,.74)]): cyl(r,.28,M(c,.75),(0,0,z),r2=.02,parent=e,n=24)
    else: ball(.24,M(c,.75),(0,0,.46),parent=e,sub=3); ball(.15,M(c,.75),(.14,.03,.36),parent=e,sub=3)
def windmill(p,parent=None,s=1,a=.4):
    e=empty(p,scale=s,parent=parent); cyl(.26,.8,M('#fff4e2',.7),(0,0,.4),r2=.17,parent=e); cyl(.24,.26,M('#2f7fb8',.6),(0,0,.92),r2=.01,parent=e)
    h=empty((0,-.25,.8),(PI/2,0,a),parent=e)
    for i in range(4):
        q=empty((0,0,0),(0,0,i*PI/2),parent=h); box(.1,.46,.015,M('#ffffff',.6),(.05,.3,0),parent=q); box(.02,.56,.03,M('#8a5a3c',.7),(0,.28,.0),parent=q)
    ball(.05,M('#e2543e',.5),(0,0,.02),parent=h,sub=2)
def snail(parent=None,lit=0,turns=2.6,tilt=0,town=True,seed=1,mood='smile'):
    sk=M('#ffb48a',.5,sss=.3); pts=[(-4.4,0,-.28),(-3.3,0,.08),(-1.8,0,.28),(0,0,.3),(1.7,0,.32),(2.75,0,.5),(3.3,0,1.3),(3.47,0,2.1),(3.5,0,2.5)]
    tube(pts,1,sk,parent,radii=[.05,.45,.72,.78,.74,.68,.58,.58,.55],smooth=True,res=12); ball(.74,sk,(3.55,0,2.55),parent=parent)
    face(parent,(3.55,0,2.55),(.75,-1,.05),.74,1.05,mood=mood)
    for sy in(-1,1):
        p=[(3.6,sy*.25,3.1),(3.75,sy*.36,3.6),(3.95,sy*.45,4.0)]; tube(p,.09,sk,parent,smooth=True); ball(.2,M('#ffffff',.2,coat=1),(3.98,sy*.46,4.1),parent=parent); ball(.1,M('#2a1418',.15,coat=1),(4.08,sy*.46-.11,4.12),parent=parent)
    S=empty((-.55,0,1.0),(0,tilt,0),1,parent); n=int(turns*48); T=turns*2*PI; hp=[];rr=[];lots=[]
    for i in range(n+1):
        t=T*i/n; k=math.exp(-.088*t); R=1.75*k; r=.98*k; a=-t+1.9; z=.35+3.0*(1-k)
        hp.append((R*math.cos(a),R*math.sin(a),z)); rr.append(r); lots.append((R,r,a,z))
    tube(hp,1,M('#e9785a',.45,coat=.3),S,radii=rr,res=16); ball(.98,M('#e9785a',.45,coat=.3),hp[0],parent=S)
    band=[(((R+r*.80)*math.cos(a)),(R+r*.80)*math.sin(a),z+r*.62) for R,r,a,z in lots]; tube(band,1,M('#ffe3b5',.6),S,radii=[r*.09 for r in rr])
    band=[(((R+r*.995)*math.cos(a)),(R+r*.995)*math.sin(a),z+r*.1) for R,r,a,z in lots]; tube(band,1,M('#b9473a',.5),S,radii=[r*.07 for r in rr])
    def lot(f,off=.6):
        i=int(f*n); R,r,a,z=lots[i]; rad=R+r*off; return V((rad*math.cos(a),rad*math.sin(a),z+r*math.sqrt(max(0,1-off*off))-.04)),a,r
    if town:
        rnd=random.Random(seed); cols=['#fff3df','#ffd9a0','#cfe8ef','#ffd0cc','#f7f0ff']; rf=['#e2543e','#2f7fb8','#f0a53a','#3a8f7b']
        f=.012;i=0
        while f<.86:
            p,a,r=lot(f); s=.45+r*.62
            e=empty(p,(0,0,a+PI/2),s,S)
            if i%5==3: tree((0,0,0),1.25,rnd.random()>.5,e)
            elif i%9==5: windmill((0,0,0),e,1.05,rnd.random())
            else: house((0,0,-.05),rnd.choice(cols),w=.55,d=.5,roof=rnd.choice(rf),lit=lit,parent=e,tall=rnd.choice([1,1,1.7,2.3]))
            f+=.03 if r>.6 else .04; i+=1
    top=lots[-1]; return S,lot,V((top[0]*math.cos(top[2]),top[0]*math.sin(top[2]),top[3]+top[1]))
# ---------- Plink
def lily(p,n,R,col,parent=None,ripple=0,rim='#ffffff',stem=True,sx=0,gl=0):
    n=V(n).normalized(); e=empty(p,n.to_track_quat('Z','Y').to_euler(),1,parent); vs=[(0,0,-.02)];fs=[];N=64;cut=.18
    for j,(rr,z) in enumerate([(.35,-.03),(.7,-.01),(.93,.03),(1,.13)]):
        for i in range(N+1):
            a=cut+(2*PI-2*cut)*i/N; vs.append((R*rr*math.cos(a),R*rr*math.sin(a),R*z))
    for i in range(N): fs.append((0,1+i,2+i))
    for j in range(3):
        for i in range(N): a=1+j*(N+1)+i; b=a+N+1; fs.append((a,b,b+1,a+1))
    o=mesh(vs,fs,M(col,.35,sss=.15,coat=.3,emit=gl),parent=e,smooth=True); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.05
    for i in range(9):
        a=cut+(2*PI-2*cut)*(i+.5)/9; tube([(.1*R*math.cos(a),.1*R*math.sin(a),.015),(.88*R*math.cos(a),.88*R*math.sin(a),.03*R)],.012,M(rim,.5),e)
    for k in range(ripple): ring(R*(.3+.3*k),.022-.005*k,M('#ffffff',.3,emit=5-k*1.5,ecol='#fff3b0'),(0,0,.07+.1*k),parent=e)
    if stem: q=V(p); tube([q,q+V((sx*.2,.25,-.7)),q+V((sx,.8,-2.5)),q+V((sx*1.6,1.1,-9))],.07,M('#2f8a4e',.6),parent,smooth=True)
    return e
def shroom(p,n,R,col,parent=None,ripple=0,sx=0,gl=0):
    n=V(n).normalized(); e=empty(p,n.to_track_quat('Z','Y').to_euler(),1,parent); vs=[];fs=[];N=48;K=10
    prof=[(math.sin(PI/2*i/K)*R,(math.cos(PI/2*i/K)-1)*R*.55) for i in range(K+1)]+[(R*.93,-R*.62),(R*.4,-R*.5),(0.01,-R*.48)]
    for r,z in prof:
        for i in range(N): vs.append((r*math.cos(2*PI*i/N),r*math.sin(2*PI*i/N),z))
    for j in range(len(prof)-1):
        for i in range(N): a=j*N+i;b=j*N+(i+1)%N; fs.append((a,a+N,b+N,b))
    mesh(vs,fs,M(col,.25,sss=.3,coat=.6,emit=gl),parent=e,smooth=True)
    for (a,t,s) in [(0,.62,.13),(1.1,.7,.1),(2.2,.6,.14),(3.3,.72,.09),(4.2,.6,.12),(5.3,.7,.11)]:
        x=math.sin(PI/2*t)*R; z=(math.cos(PI/2*t)-1)*R*.55; ball(s*R,M('#fff7e6',.4,emit=gl*.7),(x*math.cos(a),x*math.sin(a),z),(1,1,.45),parent=e,sub=3)
    for k in range(ripple): ring(R*(.28+.28*k),.022-.005*k,M('#ffffff',.3,emit=5-k*1.5,ecol='#fff3b0'),(0,0,.07+.1*k),parent=e)
    q=V(p)-n*R*.45; tube([q,q-n*.5,q+V((sx,.5,-2)),q+V((sx*1.4,.8,-9))],R*.2,M('#fff1d8',.6,sss=.2),parent,smooth=True); return e
def flower(p,n,R,col,parent=None,ripple=0,sx=0,gl=0):
    n=V(n).normalized(); e=empty(p,n.to_track_quat('Z','Y').to_euler(),1,parent)
    for i in range(7):
        a=2*PI*i/7; ball(R*.44,M(col,.4,sss=.3,emit=gl),(R*.6*math.cos(a),R*.6*math.sin(a),.03*R*(i%2)),(1,.68,.16),(0,-.18,a),parent=e,sub=3)
    ball(R*.36,M('#ffd23f',.5,emit=gl),(0,0,0),(1,1,.32),parent=e)
    for k in range(ripple): ring(R*(.3+.3*k),.022-.005*k,M('#ffffff',.3,emit=5-k*1.5,ecol='#fff3b0'),(0,0,.14+.1*k),parent=e)
    q=V(p); tube([q-n*.03,q+V((sx*.3,.3,-.8)),q+V((sx,.8,-2.6)),q+V((sx*1.5,1.1,-9))],.06,M('#3aa35c',.6),parent,smooth=True); return e
def arc(p0,p1,h):
    g=9.8; p0,p1=V(p0),V(p1); vz=math.sqrt(2*g*h); T=(vz+math.sqrt(max(0,vz*vz-2*g*(p1.z-p0.z))))/g; vx=(p1-p0)/T; v0=V((vx.x,vx.y,vz)); v1=V((vx.x,vx.y,vz-g*T))
    return (lambda t:p0+V((v0.x*t*T,v0.y*t*T,v0.z*t*T-.5*g*(t*T)**2))),v0,v1,T
# ---------- Fox / paper
def fox(p,rz=0,s=1,parent=None):
    e=empty(p,(0,0,rz),s,parent); O=M('#f0562b',.75);D=M('#c43c1b',.75);W=M('#fffaf2',.8);K=M('#3a2320',.7)
    hull([(-.5,-.17,.42),(-.5,.17,.42),(.35,-.2,.4),(.35,.2,.4),(-.42,0,.78),(.4,0,.86),(-.1,0,.3),(.5,0,.5)],O,parent=e)
    hull([(.3,-.13,.42),(.3,.13,.42),(.56,0,.5),(.56,0,.88),(.3,0,.3)],W,parent=e)
    for x in(-.4,.32):
        for y in(-.13,.13): hull([(x-.09,y-.06,.5),(x+.09,y-.06,.5),(x,y+.07,.5),(x+.01,y,.0),(x+.06,y,.0)],K,parent=e)
    hull([(.3,-.27,1.12),(.3,.27,1.12),(.36,0,1.3),(.95,0,.92),(.4,0,.8),(.32,-.2,.95),(.32,.2,.95)],O,parent=e)
    for sy in(-1,1):
        hull([(.36,sy*.275,1.1),(.95,sy*.012,.91),(.42,sy*.06,.79),(.34,sy*.215,.93)],W,parent=e)
        hull([(.28,sy*.29,1.12),(.36,sy*.06,1.26),(.42,sy*.2,1.12),(.27,sy*.27,1.62)],D,parent=e)
        hull([(.27,sy*.27,1.625),(.29,sy*.275,1.48),(.31,sy*.235,1.5)],K,parent=e)
        ball(.035,K,(.6,sy*.165,1.075),parent=e,sub=2)
    ball(.05,K,(.955,0,.925),parent=e,sub=2)
    hull([(-.45,-.05,.6),(-.45,.05,.6),(-.8,-.2,.8),(-.8,.2,.8),(-.85,0,1.0),(-.72,0,.6),(-1.08,0,1.2)],O,parent=e)
    hull([(-.86,-.15,.92),(-.86,.15,.92),(-.92,0,1.02),(-1.05,-.1,1.12),(-1.05,.1,1.12),(-1.2,0,1.5)],W,parent=e); return e
def pine(p,s=1,parent=None,c='#2f8f78',rz=0):
    e=empty(p,(0,0,rz),s,parent)
    for r,z,h in[(.34,.1,.42),(.27,.36,.4),(.19,.6,.4)]:
        n=8; vs=[(0,0,z+h)]+[((r if i%2 else r*.62)*math.cos(2*PI*i/16),(r if i%2 else r*.62)*math.sin(2*PI*i/16),z) for i in range(16)]
        mesh(vs,[(0,1+i,1+(i+1)%16) for i in range(16)],M(c,.8),parent=e)
        mesh([(0,0,z+h+.004)]+[((r if i%2 else r*.62)*.45*math.cos(2*PI*i/16),(r if i%2 else r*.62)*.45*math.sin(2*PI*i/16),z+h*.55+.006) for i in range(16)],[(0,1+i,1+(i+1)%16) for i in range(16)],M('#ffffff',.8),parent=e)
def poly(pts,mat,z,parent):
    return mesh([(x,y,z) for x,y in pts],[tuple(range(len(pts)))],mat,parent=parent)
def stone(c='#d98f5f'): return M(c,.85,noise=.22,bump=.35,nscale=5)
