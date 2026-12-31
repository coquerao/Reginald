# New set: the dining counter with its enamel tray, and Sir Reginald in ten moods seen from slightly above.
import sys, os; MODE=sys.argv[1]; ARG=sys.argv[:]; sys.argv=[sys.argv[0],'C' if MODE!='table' else 'A','1']
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pjel.py')).read(); head,rest=src.split('if not B:\n',1); splat=rest.split('else:\n    P,H=cat((0,.2,.75),look=(0,-.06)); ',1)[1]
if MODE=='table':
    a,b=head.split('# ----- room'); room,cc=b.split('# ----- Sir Reginald'); exec(a+'pal=["#ff8fb1","#ffd27a","#9fe0c0","#f7efe4","#c98a5a","#ff6f61","#b9a5ff","#7a3f28"]; gm=[G(c,.35,sss=.2,coat=.4).m for c in pal]\n'+cc)
    # y in Blender = -z in the game, z = height; the tray's inside is 6.2 wide and 8.6 deep, floor at 0
    box(60,60,.5,marble(),(0,6,-.62)); W,D=3.1,4.3
    en=G('#0d3f4f',.16,coat=.8); n=en.noise(26,3,.6); en.set('Base Color',en.ramp(n,[(.0,'#0a3645'),(.62,'#0f4a5b'),(.80,'#0f4a5b'),(.84,'#1d6a78')])); box(2*W+.5,2*D+.5,.3,en.m,(0,0,-.16),bevel=.1,seg=5)
    for x,y,sx,sy in((0,D+.17,2*W+.62,.3),(0,-D-.17,2*W+.62,.3),(W+.17,0,.3,2*D+.62),(-W-.17,0,.3,2*D+.62)): box(sx,sy,.62,brass,(x,y,.06),bevel=.13,seg=6)
    for x in(-W-.17,W+.17):
        for y in(-D-.17,D+.17): ball(.27,gold,(x,y,.32),sub=4)
    # back shelf with desserts, and lights
    wd=wood('#5a2f1c','#8a4e2b',(1,6,1)); box(40,1.6,.5,wd,(0,11.2,-.1),bevel=.08); box(40,.06,.12,gold,(0,10.38,.0)); box(40,.4,9,G('#1d5450',.7).m,(0,12.4,3)); x=-14; R=random.Random(5)
    while x<14:
        k=R.random(); m=R.choice(gm); m2=R.choice(gm); y=11.1
        if k<.35: [cyl(.55,.28,m if j%2 else m2,(x,y,.3+j*.29),bevel=.08,n=32) for j in range(R.choice([2,3,4]))]
        elif k<.65: cyl(.7,.85,m,(x,y,.58),bevel=.1,n=40); ball(.2,G('#d8142f',.1,coat=1).m,(x,y,1.18),sub=3)
        else: cyl(.38,.6,G('#f7efe4',.4).m,(x,y,.45),r2=.56,n=28); ball(.6,m,(x,y,.98),(1,1,.75),sub=4)
        x+=R.uniform(1.35,1.75)
    for i in range(40): ball(R.uniform(.05,.1),G('#ffd9a0',.3,emit=26,ecol='#ffc27a').m,(R.uniform(-13,13),R.uniform(9.6,10.2),R.uniform(.2,3.5)),sub=1)
    # still life around the tray (mostly seen on wide screens)
    dish((-5.6,6.1,-.36),1.0); [macaron((-5.6+x,6.1+y,-.18+z),c,(0,0,0),1.05) for x,y,z,c in((-.35,0,0,'#ff9ebb'),(.4,.1,0,'#9fdcc0'),(.0,-.05,.33,'#ffd27a'))]; dish((6.0,5.6,-.36),1.1); cream((6.0,5.6,-.2),.8); strawberry((6.0,5.4,.55),.8,(.3,.2,0))
    for x,y,s,ro in((-3.75,7.3,.8,(1.4,.3,.7)),(3.9,7.5,.85,(1.3,0,-.6)),(5.2,2.0,.9,(1.4,.2,.3)),(5.9,1.4,.8,(1.5,0,1.2)),(-5.3,1.2,.85,(1.3,.2,2))): strawberry((x,y,-.2),s,ro)
    for x,y,c in((-6.2,-1.2,'#c9a5f0'),(-5.4,-1.9,'#ff9ebb'),(6.2,-2.2,'#9fdcc0'),(5.4,-3.1,'#ffd27a')): macaron((x,y,-.2),c,(0,0,0),1.1)
    napkin=G('#e8476f',.8,sheen=.4).m; box(4,3,.05,napkin,(-7.4,-5.5,-.33),(0,0,.4),bevel=.02); tube([(-7.8,-7.0,-.25),(-7.0,-4.2,-.2)],.1,gold,smooth=True); ball(.42,gold,(-6.9,-3.8,-.2),(1,1.5,.35))
    for i in range(500): px,py=R.uniform(-9,9),R.uniform(-8,10); (abs(px)>3.7 or abs(py)>4.9) and ball(R.uniform(.012,.028),G('#ffffff',.6).m if i<1 else bpy.data.materials[-1],(px,py,-.35),sub=1)
    area((-9,-6,14),(0,0,0),5,2600,'#ffe9cf'); area((10,-2,10),(0,1,0),4,1300,'#ffb3cf'); area((-6,12,10),(0,4,0),5,1300,'#9fdcff'); area((0,-14,6),(0,0,0),6,350,'#fff2e0')
    import math as mm; p=mm.radians(56); L=24; tgt=(0,.9,.2); cam((0,tgt[1]-L*mm.cos(p),tgt[2]+L*mm.sin(p)),tgt,18/mm.tan(mm.radians(20)),fstop=.5,focus=(0,0,0)); c=bpy.context.scene.camera.data; c.sensor_fit='VERTICAL'; c.sensor_height=36
    shoot('g_table',spp=48,w=1700,h=1700,mist=(24,16),fog='#6a3a2a',fogs=.10,bloom=.05,expo=.02,sat=1.3,con=1.14,warm=(1.03,1,.98)); sys.exit()
#      lid, mouth, gaze
F=(-.86,-.70,-.60); O=(-.72,-.70,-.62)
M={'c':(.05,F,(0,-.06)),'l':(.05,F,(-.16,-.08)),'r':(.05,F,(.16,-.08)),'wc':(-.8,O,(0,-.10)),'wl':(-.8,O,(-.17,-.12)),'wr':(-.8,O,(.17,-.12)),'joy':(1.42,(-.60,-.72,-.64),(0,0)),'eat':(-.35,F,(0,-.16)),'splat':(.16,(-.88,-.71,-.60),(0,-.09)),'mad':(.42,(-.92,-.72,-.58),(0,-.05)),'chl':(.30,(-.74,-.70,-.64),(-.08,-.05)),'chr':(.30,(-.74,-.70,-.64),(.08,-.05)),'talk':(.0,F,(0,-.06)),'lick':(.66,(-.64,-.72,-.62),(0,-.02)),'sour':(1.0,(-.70,-.62,-.72),(0,0)),'full':(.95,(-.66,-.71,-.63),(0,0)),'m0':(.55,(-.80,-.72,-.66),(0,-.03)),'m1':(.50,(-.80,-.74,-.70),(0,-.03)),'m2':(.42,(-.80,-.74,-.70),(0,-.03)),'ta':(.0,F,(0,-.06)),'laugh':(1.42,(-.56,-.70,-.66),(0,0)),'rage':(.36,F,(0,-.02)),'dl':(1.42,(-.56,-.72,-.68),(0,0)),'dr':(1.42,(-.56,-.72,-.68),(0,0)),'smirk':(.34,(-.62,-.70,-.66),(.10,-.05)),'sad':(-.25,(-.92,-.74,-.60),(0,-.12))}
QL=float(ARG[2]) if len(ARG)>2 else 1
ITEM=MODE.startswith('it_'); POSE='c' if ITEM else MODE
lid,(m0,m1,m2),lk=M[POSE]
i0=head.index("    ring(.56,.045,gold,(.66,-1.62,.17)"); i1=head.index("    bpy.context.view_layer.update(); ctr="); head=head[:i0]+head[i1:]
head=head.replace('(.05,sx*.2,0),parent=E,smooth=True); parts.append((lid','(%f,sx*.2,0),parent=E,smooth=True); parts.append((lid'%lid)
head=head.replace('(-.4,-1.66,-.86),(-.2,-1.76,-.7),(0,-1.79,-.6),(.2,-1.76,-.7),(.4,-1.66,-.86)','(-.4,-1.66,%f),(-.2,-1.76,%f),(0,-1.79,%f),(.2,-1.76,%f),(.4,-1.66,%f)'%(m0,m1,m2,m1,m0))
CL,CR={'chl':(1.42,1.0),'chr':(1.0,1.42),'full':(1.36,1.36),'m0':(1.30,1.22),'m1':(1.24,1.18),'m2':(1.16,1.12)}.get(MODE,(1,1)); head=head.replace('chk=ball(.75,skin','chk=ball(.75*(CL if sx<0 else CR),skin')
JAW={'m1':.10,'m2':.20,'laugh':.24,'ta':.14,'rage':.20,'dl':.14,'dr':.14}.get(MODE,0); head=head.replace('chin=ball(.36,wsk,(0,-1.27,-.8)','chin=ball(.36,wsk,(0,-1.27,-.8-%f)'%JAW)
UP={'laugh':0,'rage':3,'dl':1,'dr':2}.get(MODE,0)
if UP:
    head=head.replace('paw=ball(.56,skin,(sx*1.35,-1.45,-1.42),(.9,1.15,.72),parent=P,sub=4)','up=(UP&1 if sx<0 else UP&2); paw=ball(.56,skin,(sx*1.98,-1.2,.05) if up else (sx*1.35,-1.45,-1.42),(.92,.92,1.0) if up else (.9,1.15,.72),parent=P,sub=4)')
    head=head.replace('arm=ball(.62,skin,(sx*1.5,-.6,-1.4),(.8,1.4,1.15),parent=P,sub=4)','arm=ball(.62,skin,(sx*1.82,-.85,-.75) if up else (sx*1.5,-.6,-1.4),(.72,.9,1.35) if up else (.8,1.4,1.15),parent=P,sub=4)')
TILT={'laugh':(-.24,0,0),'dl':(-.05,.17,0),'dr':(-.05,-.17,0),'smirk':(0,.10,0)}.get(MODE)
if TILT: head=head.replace('H=empty((0,0,1.25),parent=P)','H=empty((0,0,1.25),TILT,parent=P)')
if MODE=='sour': head=head.replace('(-.4,-1.66,-.700000),(-.2,-1.76,-.620000),(0,-1.79,-.720000),(.2,-1.76,-.620000),(.4,-1.66,-.700000)','(-.34,-1.70,-.66),(-.2,-1.76,-.76),(-.06,-1.79,-.64),(.08,-1.79,-.76),(.22,-1.76,-.64),(.36,-1.69,-.74)')
a,b=head.split('# ----- room'); room,cc=b.split('# ----- Sir Reginald'); exec(a+'pal=["#ff8fb1"]\n'+cc)
if ITEM: exec("fur=lambda *a,**k: None")
P,H=globals()['cat']((0,.2,.75),look=lk)
if MODE=='sad': [tube([(sx*.24,-1.64,.88),(sx*.95,-1.46,.60)],.06,G('#1c2743',.7).m,H,smooth=True) for sx in(-1,1)]
if ITEM: exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'clothes.py')).read())
if MODE=='eat': ball(.5,G('#4a0a1c',.35).m,(0,-1.52,-.98),(1.05,.62,.92),parent=H,sub=5); ball(.34,G('#ff7f97',.3,coat=.6,sss=.3).m,(0,-1.72,-1.2),(1.05,.5,.6),parent=H,sub=4); [cyl(.06,.2,G('#fffaf0',.2).m,(x,-1.83,-.66),(3.14,0,0),r2=.005,n=16,parent=H) for x in(-.24,.24)]
if MODE=='talk': ball(.3,G('#4a0a1c',.35).m,(0,-1.60,-.84),(1.0,.6,.78),parent=H,sub=5); ball(.2,G('#ff7f97',.3,coat=.6,sss=.3).m,(0,-1.73,-.95),(1.05,.5,.5),parent=H,sub=4)
if MODE=='lick': ball(.24,G('#ff7f97',.25,coat=.8,sss=.3).m,(.14,-1.86,-.60),(1.05,.42,.95),parent=H,sub=5)
def fangs(z,l=.2,xs=(-.24,.24)): [cyl(.06,l,G('#fffaf0',.2).m,(x,-1.83,z),(3.14,0,0),r2=.005,n=16,parent=H) for x in xs]
def food(z,sx=1): R=random.Random(4); [ball(R.uniform(.045,.085),G(R.choice(['#ff8fb1','#fff0d8','#f7c97a','#e86a8a']),.35,sss=.3,coat=.4).m,(R.uniform(-.24,.24)*sx,-1.74+R.uniform(-.03,.03),z+R.uniform(-.05,.05)),(1,.7,.8),parent=H,sub=3) for _ in range(17)]
DK=lambda: G('#4a0a1c',.35).m; TG=lambda: G('#ff7f97',.3,coat=.6,sss=.3).m
if MODE=='m1': ball(.26,DK(),(0,-1.58,-.80),(1.15,.6,.42),parent=H,sub=5); food(-.83)
if MODE=='m2': ball(.34,DK(),(0,-1.56,-.86),(1.1,.6,.66),parent=H,sub=5); ball(.22,TG(),(0,-1.70,-1.02),(1.05,.5,.4),parent=H,sub=4); food(-.92,1.1); fangs(-.72,.16)
if MODE=='laugh': ball(.5,DK(),(0,-1.52,-.96),(1.12,.62,.86),parent=H,sub=5); ball(.34,TG(),(0,-1.72,-1.2),(1.1,.5,.5),parent=H,sub=4); fangs(-.66)
if MODE=='rage': ball(.46,DK(),(0,-1.52,-.92),(1.3,.62,.74),parent=H,sub=5); ball(.3,TG(),(0,-1.70,-1.14),(1.2,.5,.42),parent=H,sub=4); fangs(-.68,.22); fangs(-1.06,.001); [tube([(sx*.26,-1.68,.56),(sx*.98,-1.5,.92)],.09,G('#1c2743',.7).m,H,smooth=True) for sx in(-1,1)]
if MODE=='ta': ball(.4,DK(),(0,-1.55,-.90),(1.05,.6,.78),parent=H,sub=5); ball(.27,TG(),(0,-1.72,-1.08),(1.05,.5,.45),parent=H,sub=4); fangs(-.66,.15)
if MODE in('dl','dr'): ball(.36,DK(),(0,-1.55,-.86),(1.1,.6,.7),parent=H,sub=5); ball(.24,TG(),(0,-1.71,-1.02),(1.1,.5,.45),parent=H,sub=4); fangs(-.66,.15)
if MODE.startswith('w'): ball(.12,G('#5a1026',.3).m,(0,-1.80,-.72),(1,.4,1.2),parent=H,sub=3)
if MODE=='mad': [tube([(sx*.28,-1.66,.62),(sx*.95,-1.5,.86)],.07,G('#1c2743',.7).m,H,smooth=True) for sx in(-1,1)]
if MODE=='splat': s2=splat.split('dish((0,-2.35')[0]; exec('J=G('+s2.split('J=G(',1)[1].replace('\n    ','\n'))
area((-5,-7,8.5),(0,0,1.5),3,850,'#ffe6c4'); area((5.5,-3,5.5),(0,0,1.5),2.2,520,'#ff9fc0'); area((-5,5,7),(0,0,2.5),3,900,'#8fd8ff'); area((4,5,6),(0,0,2.5),2,500,'#ffd08a'); area((0,-9,1.5),(0,0,1),4,170,'#fff2e0')
cam((0,-12.4,6.6),(0,0,1.5),78); s=bpy.context.scene; s.camera.data.dof.use_dof=False; s.render.film_transparent=True; s.render.resolution_x=int((640 if ITEM else 760)*QL); s.render.resolution_y=int((1020 if ITEM else 807)*QL)
if ITEM: s.camera.data.sensor_fit='VERTICAL'; s.camera.data.sensor_height=54; s.camera.data.shift_y=1/6
s.render.film_transparent=True; s.cycles.samples=(24 if ITEM else 15) if QL==1 else 12
s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Punchy'; s.view_settings.exposure=.25; I=s.render.image_settings
if hasattr(I,'media_type'): I.media_type='IMAGE'
I.file_format='PNG'; I.color_mode='RGBA'; I.color_depth='8'; s.render.filepath=os.environ.get('ART_OUT','/tmp/reginald-art')+f'/hi_{MODE}.png' if QL==1 else f'/tmp/lo_{MODE}.png'; t=time.time(); bpy.ops.render.render(write_still=True); print('DONE',MODE,round(time.time()-t))
