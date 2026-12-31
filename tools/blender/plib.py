"""Finished-game look: HDRI lighting, node materials, fur, scattering, and a film-style post chain."""
import sys, os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); HDR=os.environ.get('HDRI_DIR','hdr'); ART=os.environ.get('ART_OUT','/tmp/reginald-art'); os.makedirs(ART,exist_ok=True)
ARG=sys.argv; sys.argv=[ARG[0],'none']+ARG[2:]
from build import *
import lib, numpy as np, time
sys.argv=ARG
Q=float(ARG[2]) if len(ARG)>2 and ARG[2][0] in "0123456789." else 1
def preset(hdri=None,strength=1,rot=0,bg=None,bgblur=None):
    s=reset(); s.view_settings.view_transform='Standard'
    s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.025; s.cycles.max_bounces=9; s.cycles.transmission_bounces=9; s.cycles.transparent_max_bounces=10; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=4; s.render.use_persistent_data=False; s.cycles.sample_clamp_indirect=6
    s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_light_tree=True
    vl=s.view_layers[0]; vl.use_pass_mist=True; vl.use_pass_emit=False
    w=s.world; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); A=nt.nodes.new; L=nt.links.new; out=A('ShaderNodeOutputWorld')
    if hdri:
        e=A('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{HDR}/{hdri}.exr'); m=A('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(0,0,rot); t=A('ShaderNodeTexCoord'); L(t.outputs['Generated'],m.inputs[0]); L(m.outputs[0],e.inputs[0])
        b=A('ShaderNodeBackground'); L(e.outputs[0],b.inputs[0]); b.inputs[1].default_value=strength
    else: b=A('ShaderNodeBackground'); b.inputs[1].default_value=strength
    if bg:
        t=A('ShaderNodeTexCoord'); sp=A('ShaderNodeSeparateXYZ'); L(t.outputs['Window'],sp.inputs[0]); r=A('ShaderNodeValToRGB'); L(sp.outputs['Y'],r.inputs[0]); E=r.color_ramp.elements
        while len(E)<len(bg): E.new(.5)
        for i,(p,c) in enumerate(bg): E[i].position=p
        for i,(p,c) in enumerate(bg): E[i].color=hexc(c)
        b2=A('ShaderNodeBackground'); L(r.outputs[0],b2.inputs[0]); lp=A('ShaderNodeLightPath'); mx=A('ShaderNodeMixShader'); L(lp.outputs['Is Camera Ray'],mx.inputs[0]); L(b.outputs[0],mx.inputs[1]); L(b2.outputs[0],mx.inputs[2]); L(mx.outputs[0],out.inputs[0])
    else: L(b.outputs[0],out.inputs[0])
    return s
class G:
    """tiny node-graph helper around a Principled material"""
    def __init__(s,col='#ffffff',rough=.5,**k):
        s.m=bpy.data.materials.new('g'); s.m.use_nodes=True; s.nt=s.m.node_tree; s.nt.nodes.clear()
        s.b=s.n('BsdfPrincipled'); s.o=s.n('OutputMaterial'); s.l(s.b,s.o); s.set('Base Color',col); s.set('Roughness',rough)
        for a,v in k.items(): s.set({'metal':'Metallic','trans':'Transmission Weight','ior':'IOR','sss':'Subsurface Weight','coat':'Coat Weight','coatr':'Coat Roughness','sheen':'Sheen Weight','ecol':'Emission Color','emit':'Emission Strength','alpha':'Alpha','sssr':'Subsurface Radius','ssss':'Subsurface Scale','aniso':'Anisotropic','spec':'Specular IOR Level','film':'Thin Film Thickness'}[a],v)
    def n(s,t,**k):
        x=s.nt.nodes.new('ShaderNode'+t)
        for a,v in k.items():
            if a in x.inputs: x.inputs[a].default_value=hexc(v) if isinstance(v,str) else v
            else: setattr(x,a,v)
        return x
    def l(s,a,b,i=0,o=0): s.nt.links.new(a.outputs[o] if hasattr(a,'outputs') else a, b.inputs[i] if hasattr(b,'inputs') else b)
    def set(s,k,v):
        if isinstance(v,str): v=hexc(v)
        if hasattr(v,'outputs'): s.l(v,s.b,k)
        else: s.b.inputs[k].default_value=v
        return s
    def coord(s,kind='Object',scale=None):
        t=s.n('TexCoord'); q=t.outputs[kind]
        if scale is not None: m=s.n('Mapping'); m.inputs['Scale'].default_value=scale if hasattr(scale,'__len__') else (scale,)*3; s.nt.links.new(q,m.inputs[0]); q=m.outputs[0]
        return q
    def noise(s,scale,detail=6,rough=.55,dist=0,co=None,out=0):
        x=s.n('TexNoise'); x.inputs['Scale'].default_value=scale; x.inputs['Detail'].default_value=detail; x.inputs['Roughness'].default_value=rough; x.inputs['Distortion'].default_value=dist; s.nt.links.new(co or s.coord(),x.inputs['Vector']); return x
    def ramp(s,src,stops,o=0,interp='LINEAR'):
        r=s.n('ValToRGB'); s.l(src,r,0,o); E=r.color_ramp.elements; r.color_ramp.interpolation=interp
        while len(E)<len(stops): E.new(.5)
        for i,(p,c) in enumerate(stops): E[i].position=p
        for i,(p,c) in enumerate(stops): E[i].color=hexc(c) if isinstance(c,str) else (c,c,c,1)
        return r
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('Mix'); x.data_type='RGBA'; x.blend_type=mode; I=x.inputs
        for v,k in((f,0),(a,6),(b,7)):
            if hasattr(v,'outputs'): s.nt.links.new(v.outputs[0],I[k])
            elif isinstance(v,str): I[k].default_value=hexc(v)
            elif hasattr(v,'is_linked'): s.nt.links.new(v,I[k])
            else: I[k].default_value=v
        class W: outputs=[x.outputs[2]]
        return W
    def math(s,op,a,b=0):
        x=s.n('Math'); x.operation=op
        for i,v in enumerate((a,b)):
            if hasattr(v,'outputs'): s.nt.links.new(v.outputs[0],x.inputs[i])
            elif hasattr(v,'is_linked'): s.nt.links.new(v,x.inputs[i])
            else: x.inputs[i].default_value=v
        return x
    def bump(s,h,strength=.3,dist=.02,prev=None):
        b=s.n('Bump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist; s.nt.links.new(h.outputs[0],b.inputs['Height'])
        if prev: s.nt.links.new(prev.outputs[0],b.inputs['Normal'])
        s.nt.links.new(b.outputs[0],s.b.inputs['Normal']); return b
    def absorb(s,c,d):
        v=s.n('VolumeAbsorption'); v.inputs['Color'].default_value=hexc(c); v.inputs['Density'].default_value=d; s.l(v,s.o,'Volume'); return s
def grp(objs,name='c'):
    c=bpy.data.collections.new(name)
    for o in objs:
        for u in list(o.users_collection): u.objects.unlink(o)
        c.objects.link(o)
    return c
def inst(coll,loc,rot=(0,0,0),s=1,parent=None):
    e=bpy.data.objects.new('i',None); e.instance_type='COLLECTION'; e.instance_collection=coll; e.location=loc; e.rotation_euler=rot; e.scale=s if hasattr(s,'__len__') else(s,)*3; return link(e,parent)
def smart(o,parent=None,loc=(0,0,0),rot=(0,0,0),s=1):
    """linked duplicate of an object"""
    d=o.copy(); d.location=loc; d.rotation_euler=rot; d.scale=s if hasattr(s,'__len__') else(s,)*3; d.parent=None; return link(d,parent)
def evalmesh(o):
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); e=o.evaluated_get(dg); me=e.to_mesh(); me.calc_loop_triangles(); M4=np.array(o.matrix_world)
    v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); v=v.reshape(-1,3)@M4[:3,:3].T+M4[:3,3]; t=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('vertices',t); e.to_mesh_clear(); return v,t.reshape(-1,3)
def sample(o,n,seed=0):
    r=np.random.default_rng(seed); v,t=evalmesh(o); a,b,c=v[t[:,0]],v[t[:,1]],v[t[:,2]]; cr=np.cross(b-a,c-a); ar=np.linalg.norm(cr,axis=1); i=r.choice(len(t),n,p=ar/ar.sum()); u=r.random((n,2)); f=u.sum(1)>1; u[f]=1-u[f]
    p=a[i]+(b[i]-a[i])*u[:,:1]+(c[i]-a[i])*u[:,1:]; N=cr[i]/ar[i][:,None]; ce=v.mean(0); return p,N,r
def fur(o,n,length,mat,comb=(0,0,-1),lay=.6,rad=.006,seed=0,mask=None,clump=.25,curl=.1,K=5):
    p,N,r=sample(o,n,seed)
    if mask is not None: k=mask(p,N); p,N=p[k],N[k]
    n=len(p); C=comb(p,N) if callable(comb) else np.tile(np.array(comb,float),(n,1)); T=C-N*(C*N).sum(1,keepdims=True); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-6
    ln=(length(p,N) if callable(length) else np.full(n,length))*r.uniform(.6,1.15,n); cl=r.standard_normal((max(1,n//40),3)); idx=((p*7).sum(1)*37).astype(int)%len(cl) if n else []
    J=cl[idx]*clump+r.standard_normal((n,3))*curl; D=N*(1-lay)+T*lay+J*.5; D/=np.linalg.norm(D,axis=1,keepdims=True); pts=np.empty((n,K,3))
    for k in range(K):
        u=k/(K-1); q=N*(1-lay)*(1-.5*u)+T*(lay*(.55+.75*u))+J*.45*u; q/=np.linalg.norm(q,axis=1,keepdims=True)+1e-6; pts[:,k]=p if k==0 else pts[:,k-1]+q*(ln/(K-1))[:,None]
    h=bpy.data.hair_curves.new('fur'); h.add_curves([K]*n); h.points.foreach_set('position',pts.astype(np.float32).ravel())
    R=np.tile(np.linspace(1,.12,K),n)*rad; at=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); at.data.foreach_set('value',R.astype(np.float32)); h.materials.append(mat)
    ob=bpy.data.objects.new('fur',h); bpy.context.scene.collection.objects.link(ob); return ob
def hairmat(c,var=.25,rough=.35):
    m=bpy.data.materials.new('hair'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); h=nt.nodes.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='COLOR'; o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(h.outputs[0],o.inputs[0]); h.inputs['Roughness'].default_value=rough; h.inputs['Radial Roughness'].default_value=.45; h.inputs['Coat'].default_value=.1
    i=nt.nodes.new('ShaderNodeHairInfo'); r=nt.nodes.new('ShaderNodeValToRGB'); q=hexc(c); r.color_ramp.elements[0].color=tuple(x*(1-var) for x in q[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,x*(1+var)) for x in q[:3])+(1,); nt.links.new(i.outputs['Random'],r.inputs[0]); nt.links.new(r.outputs[0],h.inputs['Color']); return m
def sub(o,l=2): u=o.modifiers.new('u','SUBSURF'); u.levels=l; u.render_levels=l; return o
# ---------------------------------------------------------------- post
def agx(x):
    Mi=np.array([[.842479062253094,.0784335999999992,.0792237451477643],[.0423282422610123,.878468636469772,.0791661274605434],[.0423756549057051,.0784336,.879142973793104]]); Mo=np.array([[1.19687900512017,-.0980208811401368,-.0990297440797205],[-.0528968517574562,1.15190312990417,-.0989611768448433],[-.0529716355144438,-.0980434501171241,1.15107367264116]])
    x=np.maximum(x@Mi.T,1e-10); x=np.clip((np.log2(x)+12.47393)/(4.026069+12.47393),0,1); a=x*x; b=a*a; return x,15.5*b*a-40.14*b*x+31.96*b-6.868*a*x+.4298*a+.1191*x-.00232,Mo
def post(exr,out,fog=None,fogp=1.4,fogs=0,skyf=.2,bloom=.10,thr=1.0,expo=0,sat=1.25,con=1.12,rays=None,warm=(1,1,1),lift=(0,0,0),vig=.28,sharp=.35,size=None,grain=.006):
    import OpenEXR,cv2
    f=OpenEXR.File(exr); ch={k:v for p in f.parts for k,v in p.channels.items()}
    rgb=None;mist=None
    for c,v in ch.items():
        if 'Combined' in c: rgb=v.pixels[...,:3].astype(np.float32) if v.pixels.ndim==3 else rgb
        if 'Mist' in c: mist=v.pixels.astype(np.float32); mist=mist[...,0] if mist.ndim==3 else mist
    H,W=rgb.shape[:2]; rgb=np.nan_to_num(rgb)
    if fogs and mist is not None: a=(np.clip(mist,0,1)**fogp*fogs*(1-(1-skyf)*np.clip((mist-.95)/.05,0,1)))[...,None]; fc=np.array(hexc(fog)[:3],np.float32) if isinstance(fog,str) else fog; rgb=rgb*(1-a)+fc*a
    br=np.maximum(rgb-thr,0); br=np.minimum(br,14); g=np.zeros_like(rgb)
    for s,w in((.004,1.),(.012,.8),(.035,.6),(.09,.45)): g+=w*cv2.GaussianBlur(br,(0,0),s*H)
    rgb=rgb+g*bloom*2.2
    if rays:
        (cx,cy),st,col=rays; m=np.clip(rgb.mean(2)-.6,0,3); acc=np.zeros_like(m); 
        for i in range(48):
            z=1+i/48*1.1; A=np.array([[z,0,cx*W*(1-z)],[0,z,cy*H*(1-z)]],np.float32); acc+=cv2.warpAffine(m,A,(W,H))*(.965**i)
        rgb=rgb+cv2.GaussianBlur(acc/48,(0,0),3)[...,None]*st*np.array(hexc(col)[:3],np.float32)*3
    rgb=rgb*2**expo*np.array(warm,np.float32); x,c,Mo=agx(rgb.reshape(-1,3)); c=np.clip(c,0,1); 
    l=c@np.array([.2126,.7152,.0722]); c=np.clip(l[:,None]+(c-l[:,None])*sat,0,None); c=np.clip(c@Mo.T,0,1).reshape(H,W,3).astype(np.float32)   # AgX leaves display-encoded values
    c=np.clip((c-.5)*con+.5,0,1)+np.array(lift,np.float32)*(1-c); yy,xx=np.mgrid[0:H,0:W]; d=np.hypot((xx/W-.5)*1.0,(yy/H-.5)*1.05); c*=(1-vig*np.clip((d-.28)/.45,0,1)**1.6)[...,None]
    c+=sharp*(c-cv2.GaussianBlur(c,(0,0),1.2)); c+=np.random.default_rng(1).standard_normal((H,W,1))*grain; im=(np.clip(c,0,1)*255).astype(np.uint8)
    if size: im=cv2.resize(im,size,interpolation=cv2.INTER_LANCZOS4)
    cv2.imwrite(out,im[...,::-1])
def shoot(name,spp=30,w=900,h=1600,mist=(8,40),**p):
    s=bpy.context.scene; s.world.mist_settings.start=mist[0]; s.world.mist_settings.depth=mist[1]; s.world.mist_settings.falloff='LINEAR'
    s.render.resolution_x=int(w*Q); s.render.resolution_y=int(h*Q); s.cycles.samples=int(max(24,spp*(1 if Q>.7 else .6))); I=s.render.image_settings
    if hasattr(I,'media_type'): I.media_type='MULTI_LAYER_IMAGE'
    I.file_format='OPEN_EXR_MULTILAYER'; I.color_depth='16'; f=f'{ART}/{name}.exr'; s.render.filepath=f; t=time.time(); bpy.ops.render.render(write_still=True)
    import json; json.dump(p,open(f'{ART}/{name}.json','w')); post(f,f'{ART}/{name}.png',**p); print('DONE',name,round(time.time()-t),'s',flush=True)
