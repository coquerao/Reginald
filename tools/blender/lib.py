import bpy, bmesh, math, random, sys
from mathutils import Vector as V, Matrix, Euler, Quaternion
PI=math.pi
ROOT=None
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.use_denoising=True; s.cycles.max_bounces=10; s.cycles.transmission_bounces=8
    s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.cycles.sample_clamp_indirect=4
    for v in('Khronos PBR Neutral','Standard'):
        try: s.view_settings.view_transform=v; break
        except TypeError: pass
    s.world=bpy.data.worlds.new('w'); setroot(None); MC.clear()
    return s
def setroot(r):
    global ROOT; ROOT=r
def empty(loc=(0,0,0),rot=(0,0,0),scale=1,parent=None):
    e=bpy.data.objects.new('e',None); e.empty_display_size=.1
    e.location=loc; e.rotation_euler=rot; e.scale=(scale,)*3
    return link(e,parent)
def link(o,parent=None):
    bpy.context.scene.collection.objects.link(o)
    p=parent or ROOT
    if p: o.parent=p
    return o
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple((x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4) for x in c)+(1,)
MC={}
def M(col,rough=.45,metal=0,trans=0,emit=0,sss=0,coat=0,ior=1.45,alpha=1,noise=0,bump=0,nscale=8,vol=None,ecol=None):
    k=(col,rough,metal,trans,emit,sss,coat,ior,alpha,noise,bump,nscale,vol,ecol)
    if k in MC: return MC[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes.get('Principled BSDF')
    if not b:
        nt.nodes.clear(); b=nt.nodes.new('ShaderNodeBsdfPrincipled'); o=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(b.outputs[0],o.inputs[0])
    I=b.inputs; c=hexc(col)
    I['Base Color'].default_value=c; I['Roughness'].default_value=rough; I['Metallic'].default_value=metal
    I['Transmission Weight'].default_value=trans; I['IOR'].default_value=ior; I['Alpha'].default_value=alpha
    I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.3,.2,.15); I['Coat Weight'].default_value=coat
    if emit: I['Emission Color'].default_value=hexc(ecol or col); I['Emission Strength'].default_value=emit
    if noise or bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=nscale; n.inputs['Detail'].default_value=6
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        if noise:
            r=nt.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.3; r.color_ramp.elements[1].position=.7
            r.color_ramp.elements[0].color=tuple(x*(1-noise) for x in c[:3])+(1,); r.color_ramp.elements[1].color=tuple(min(1,x*(1+noise*.6)) for x in c[:3])+(1,)
            nt.links.new(n.outputs[0],r.inputs[0]); nt.links.new(r.outputs[0],I['Base Color'])
        if bump:
            bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.05
            nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    if vol:
        va=nt.nodes.new('ShaderNodeVolumeAbsorption'); va.inputs['Color'].default_value=hexc(vol[0]); va.inputs['Density'].default_value=vol[1]
        out=[x for x in nt.nodes if x.type=='OUTPUT_MATERIAL'][0]; nt.links.new(va.outputs[0],out.inputs['Volume'])
    MC[k]=m; return m
def finish(me,mat,loc,rot,scale,parent,bevel,seg,smooth):
    o=bpy.data.objects.new('o',me); o.location=loc; o.rotation_euler=rot
    o.scale=scale if hasattr(scale,'__len__') else (scale,)*3
    if mat: me.materials.append(mat)
    if smooth:
        for p in me.polygons: p.use_smooth=True
    if bevel:
        b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=.4; b.harden_normals=False
    return link(o,parent)
def mesh(vs,fs,mat,loc=(0,0,0),rot=(0,0,0),scale=1,parent=None,bevel=0,seg=3,smooth=False):
    me=bpy.data.meshes.new('m'); me.from_pydata([tuple(v) for v in vs],[],fs); me.update()
    return finish(me,mat,loc,rot,scale,parent,bevel,seg,smooth)
def hull(vs,mat,loc=(0,0,0),rot=(0,0,0),scale=1,parent=None,bevel=0,seg=3,smooth=False):
    bm=bmesh.new()
    for v in vs: bm.verts.new(v)
    r=bmesh.ops.convex_hull(bm,input=bm.verts)
    bmesh.ops.delete(bm,geom=[g for g in r['geom_interior'] if isinstance(g,bmesh.types.BMVert)],context='VERTS')
    bmesh.ops.dissolve_limit(bm,angle_limit=.02,verts=bm.verts,edges=bm.edges); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    me=bpy.data.meshes.new('h'); bm.to_mesh(me); bm.free()
    return finish(me,mat,loc,rot,scale,parent,bevel,seg,smooth)
def box(sx,sy,sz,mat,loc=(0,0,0),rot=(0,0,0),parent=None,bevel=0,seg=3):
    vs=[(x*sx/2,y*sy/2,z*sz/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)]
    return hull(vs,mat,loc,rot,1,parent,bevel,seg)
def cyl(r,h,mat,loc=(0,0,0),rot=(0,0,0),r2=None,n=48,parent=None,bevel=0,smooth=True):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h)
    me=bpy.data.meshes.new('c'); bm.to_mesh(me); bm.free()
    o=finish(me,mat,loc,rot,1,parent,bevel,3,False)
    if smooth and n>12:
        for p in me.polygons: p.use_smooth=len(p.vertices)==4
    return o
def ball(r,mat,loc=(0,0,0),scale=1,rot=(0,0,0),parent=None,sub=4):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r)
    me=bpy.data.meshes.new('s'); bm.to_mesh(me); bm.free()
    return finish(me,mat,loc,rot,scale,parent,0,1,True)
def tube(pts,r,mat,parent=None,closed=False,radii=None,res=6,loc=(0,0,0),rot=(0,0,0),smooth=False):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=1 if radii else r; c.bevel_resolution=res; c.use_fill_caps=True
    if smooth:
        s=c.splines.new('NURBS'); s.points.add(len(pts)-1); s.order_u=4; s.use_endpoint_u=True; s.resolution_u=10
    else:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts):
        s.points[i].co=(p[0],p[1],p[2],1)
        if radii: s.points[i].radius=radii[i]
    s.use_cyclic_u=closed
    if hasattr(s,'use_smooth'): s.use_smooth=True
    o=bpy.data.objects.new('t',c); o.location=loc; o.rotation_euler=rot; c.materials.append(mat); return link(o,parent)
def ring(R,r,mat,loc=(0,0,0),rot=(0,0,0),parent=None,n=96):
    return tube([(R*math.cos(2*PI*i/n),R*math.sin(2*PI*i/n),0) for i in range(n)],r,mat,parent,True,loc=loc,rot=rot)
def solid(kind,r=1):
    p=(1+5**.5)/2
    S={'tetra':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],
       'cube':[(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)],
       'octa':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],
       'icosa':[q for a in(-1,1) for b in(-p,p) for q in((0,a,b),(a,b,0),(b,0,a))],
       'dodeca':[(x,y,z) for x in(-1,1) for y in(-1,1) for z in(-1,1)]+[q for a in(-1/p,1/p) for b in(-p,p) for q in((0,a,b),(a,b,0),(b,0,a))]}[kind]
    return [V(v).normalized()*r for v in S]
def look(o,target):
    o.rotation_euler=(V(target)-V(o.location)).to_track_quat('-Z','Y').to_euler()
def cam(loc,target,lens=50,fstop=None,focus=None,shift=(0,0)):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; c.shift_x,c.shift_y=shift
    o=bpy.data.objects.new('cam',c); bpy.context.scene.collection.objects.link(o); o.location=loc; look(o,target); bpy.context.scene.camera=o
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=(V(focus or target)-V(loc)).length
    return o
def area(loc,target,size,power,col='#ffffff'):
    l=bpy.data.lights.new('a','AREA'); l.size=size; l.energy=power; l.color=hexc(col)[:3]
    o=bpy.data.objects.new('a',l); bpy.context.scene.collection.objects.link(o); o.location=loc; look(o,target); o.visible_camera=False; return o
def sun(d,power,col='#ffffff',ang=.03):
    l=bpy.data.lights.new('s','SUN'); l.energy=power; l.color=hexc(col)[:3]; l.angle=ang
    o=bpy.data.objects.new('s',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=V(d).to_track_quat('-Z','Y').to_euler(); return o
def point(loc,power,col='#ffffff',r=.2):
    l=bpy.data.lights.new('p','POINT'); l.energy=power; l.color=hexc(col)[:3]; l.shadow_soft_size=r
    o=bpy.data.objects.new('p',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.visible_camera=False; o.visible_transmission=False; o.visible_glossy=False; return o
def world(stops,amb='#ffffff',power=.6):
    w=bpy.context.scene.world; w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); L(tc.outputs['Window'],sp.inputs[0])
    r=N('ShaderNodeValToRGB'); L(sp.outputs['Y'],r.inputs[0]); e=r.color_ramp.elements
    while len(e)<len(stops): e.new(.5)
    for i,(p,c) in enumerate(stops): e[i].position=p
    for i,(p,c) in enumerate(stops): e[i].color=hexc(c)
    b1=N('ShaderNodeBackground'); L(r.outputs[0],b1.inputs[0]); b2=N('ShaderNodeBackground'); b2.inputs[0].default_value=hexc(amb); b2.inputs[1].default_value=power
    lp=N('ShaderNodeLightPath'); mx=N('ShaderNodeMixShader'); L(lp.outputs['Is Camera Ray'],mx.inputs[0]); L(b2.outputs[0],mx.inputs[1]); L(b1.outputs[0],mx.inputs[2])
    o=N('ShaderNodeOutputWorld'); L(mx.outputs[0],o.inputs[0])
def face(parent,c,d,r,s=1,mat='#2a1418',mood='smile',up=(0,0,1)):
    """eyes + smile on a sphere of radius r at c looking toward d"""
    d=V(d).normalized(); q=d.to_track_quat('Z','Y'); e=empty(c,q.to_euler(),1,parent); m=M(mat,.15,coat=1)
    if mood=='sneeze':
        S=lambda x,y,k=1.012:V((x*s,y*s,math.sqrt(max(.05,1-(x*s)**2-(y*s)**2)))).normalized()*r*k
        for sx in(-1,1):
            tube([S(sx*.48,.3),S(sx*.2,.16),S(sx*.48,.02)],.036*s*r,m,e); ball(.1*s*r,M('#ff7a7a',.6),S(sx*.56,-.12,1),(1,.7,.35),parent=e)
        ball(.2*s*r,m,S(0,-.24,.97),(.85,1.15,.45),parent=e); ball(.12*s*r,M('#ff6f7f',.5),S(0,-.31,1.03),(1,.7,.3),parent=e); return e
    for sx in(-1,1):
        a=.34*s; p=V((sx*math.sin(a),.12*s,math.cos(a)))*r
        ball(.13*s*r,m,p,(1,1.25,.5),parent=e); ball(.04*s*r,M('#ffffff',.3,emit=1),p+V((.04*s*r,.07*s*r,.07*s*r)),parent=e,sub=2)
        ball(.09*s*r,M('#ff7a7a',.6),V((sx*math.sin(a*1.75),-.1*s,math.cos(a*1.75)))*r,(1,.7,.35),parent=e)
    pts=[]
    for i in range(13):
        t=-1+i/6; x=.16*s*t; y=(-.14*s+.1*s*t*t) if mood=='smile' else(-.06*s-.09*s*t*t)
        pts.append(V((x,y,1)).normalized()*r*1.005)
    tube(pts,.028*s*r,m,e)
    return e
def render(path,w=864,h=1536,spp=50):
    s=bpy.context.scene; q=float(sys.argv[2]) if len(sys.argv)>2 else 1
    s.render.resolution_x=int(w*q); s.render.resolution_y=int(h*q); s.cycles.samples=max(16,int(spp*(q if q<1 else 1)))
    s.render.filepath=path; s.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True)

def win(u,v,dist,asp=864/1536):
    """world point seen at window coords u,v (0..1) at a distance"""
    o=bpy.context.scene.camera; h=18/o.data.lens; bpy.context.view_layer.update()
    return o.matrix_world@(V(((u-.5)*2*h*asp,(v-.5)*2*h,-1))*dist)
