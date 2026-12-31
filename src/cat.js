// Sir Reginald in 3D: the sculpted body (assets/cat.bin), real fur, eyes, lids, brows, teeth, tongue and whiskers, and the skeleton that
// moves them. Everything he does is a set of targets for his parts ("channels"); springs carry each part there, so all movement is smooth.
{
  const V = T.Vector3, Q = T.Quaternion, sm = (a, b, x) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); }, bump = (x, c, w) => Math.exp(-(((x - c) / w) ** 2)), sin = Math.sin, cos = Math.cos, PI = Math.PI;
  const X_ = new V(1, 0, 0), q1 = new Q(), q2 = new Q(), q3 = new Q(), a1 = new V(), a2 = new V(), a3 = new V(), a4 = new V(), a5 = new V(), m1 = new T.Matrix4();
  const PATS = ['plain', 'tabby', 'spots', 'half', 'galaxy', 'rainbow', 'melon', 'tux', 'cow', 'hearts', 'zebra', 'siam'];
  /* ---------- fur: the same skin drawn many times, each layer a little further out and a little emptier ---------- */
  const noise = (() => { const n = 64, d = new Uint8Array(n * n * n * 4); let s = 7; const r = () => (s = (s * 16807) % 2147483647) / 2147483647; for (let i = 0; i < d.length; i += 4) { d[i] = r() * 255; d[i + 1] = r() * 255; d[i + 2] = r() * 255; d[i + 3] = 255; } const t = new T.Data3DTexture(d, n, n, n); t.format = T.RGBAFormat; t.minFilter = t.magFilter = T.LinearFilter; t.wrapS = t.wrapT = t.wrapR = T.RepeatWrapping; t.needsUpdate = true; return t; })();
  const U = { nz: { value: noise }, fluff: { value: 1 }, wind: { value: new V() }, mo: { value: new T.Vector4() }, fat: { value: 0 }, fur: { value: new T.Color('#3a5080') }, alt: { value: new T.Color('#fbf1e2') }, pat: { value: 0 }, time: { value: 0 }, tint: { value: new T.Color(1, 1, 1) }, lk: { value: new V(-.5, .8, .5) }, ck: { value: new T.Color() }, la: { value: new V(1, .5, 0) }, ca: { value: new T.Color() }, lb: { value: new V(-.5, .4, -1) }, cb: { value: new T.Color() }, sky: { value: new T.Color() }, gnd: { value: new T.Color() }, clip: { value: new T.Vector2(-99, 99) }, wet: { value: 0 }, cov: { value: new T.Vector4() } };
  const PARS = 'uniform float fluff,fat,wet;uniform vec3 wind;uniform vec4 mo,cov;';
  const SHAPE = `vec3 shape(vec3 p){                                              // belly, and the lips
 float b=exp(-pow((p.y-1.45)/.85,2.));float ax=abs(p.x),s=p.x<0.?-1.:1.;p.x+=s*min(ax,1.15)*fat*.34*b;if(ax<1.25&&p.y<2.9)p.z+=max(p.z,-.4)*fat*.36*b;
 if(p.z>.6&&p.y>2.5&&p.y<3.7){float g=exp(-(pow((ax-.47)/.24,2.)+pow((p.y-3.05)/.26,2.)));p.y+=mo.x*.19*g;p.x+=s*mo.y*.16*g;p.z-=abs(mo.x)*.05*g;float c=exp(-(p.x*p.x/.34+pow(p.y-3.03,2.)/.10));p.x*=1.-.42*mo.z*c;p.z+=.15*mo.z*c;float j=smoothstep(3.12,2.95,p.y);p.x+=mo.w*.16*j*exp(-p.x*p.x/.5);}return p;}`;
  const FURV = `attribute float sh;attribute vec4 comb,mask;varying vec3 vR,vN,vW,vC;varying vec4 vM;varying float vH,vA;uniform vec3 off;${PARS}
#include <common>
#include <skinning_pars_vertex>
${SHAPE}
void main(){vR=position+off;vM=mask;vH=sh;vA=comb.w;vec3 transformed=position;
#ifdef USE_SKINNING
 transformed=shape(position);
#endif
 vec3 objectNormal=normal,cb=comb.xyz;
#include <skinbase_vertex>
#ifdef USE_SKINNING
 mat4 sk=mat4(0.);sk+=skinWeight.x*boneMatX;sk+=skinWeight.y*boneMatY;sk+=skinWeight.z*boneMatZ;sk+=skinWeight.w*boneMatW;sk=bindMatrixInverse*sk*bindMatrix;objectNormal=normalize(vec4(sk*vec4(objectNormal,0.)).xyz);cb=vec4(sk*vec4(cb,0.)).xyz;
#endif
#include <skinning_vertex>
 float L=mask.z*.4*fluff*(1.-wet*.55);
#ifdef USE_SKINNING
 {float ax=abs(position.x),y=position.y;L*=1.-.82*cov.x*smoothstep(2.05,2.35,y)*smoothstep(2.95,2.75,y)*smoothstep(1.25,1.05,ax);L*=1.-.9*cov.y*smoothstep(.95,.75,y)*step(-.5,position.z)*step(ax,1.25);L*=1.-.85*cov.z*smoothstep(4.78,4.95,y)*smoothstep(1.0,.8,ax);L*=1.-.8*cov.w*smoothstep(.45,.7,y)*smoothstep(1.7,1.4,y)*smoothstep(1.45,1.3,ax);}
#endif
 vec3 lay=cb*(.75+wet*.8)+wind;transformed+=(objectNormal*sh*(1.-.30*sh)+lay*sh*sh)*L;
 vec4 w=modelMatrix*vec4(transformed,1.);vW=w.xyz;vN=normalize(mat3(modelMatrix)*objectNormal);vC=normalize(mat3(modelMatrix)*(objectNormal*(1.-sh*.6)+lay*sh));gl_Position=projectionMatrix*viewMatrix*w;}`;
  const FURF = `precision highp sampler3D;uniform sampler3D nz;uniform vec3 fur,alt,tint,lk,ck,la,ca,lb,cb,sky,gnd;uniform float pat,time,wet;uniform vec2 clip;varying vec3 vR,vN,vW,vC;varying vec4 vM;varying float vH,vA;
float h2(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
vec3 hue(float h){return clamp(abs(mod(h*6.+vec3(0,4,2),6.)-3.)-1.,0.,1.);}
float ln(vec3 p){return texture(nz,p*.021).g*.62+texture(nz,p*.047).b*.38;}
float heart(vec2 p){p.x=abs(p.x);p.y+=.25;return length(p-vec2(.25,.5)*min(1.,max(p.y,0.)*2.))-.27;}
void main(){if(vH>0.&&vM.z<.03)discard;vec4 a=texture(nz,vR*1.18);if(vH>0.&&a.r<.02+.62*pow(vH,.85))discard;vec4 b=texture(nz,vR*.21+3.);vec3 n=normalize(vN),v=normalize(cameraPosition-vW);float bare=vM.y,ins=vM.w,cr=vM.x,al=1.;
 if(vH>0.){if(vM.z<.03)discard;float th=mix(.20,.80,pow(vH,.85))+(b.r-.5)*.30*vH;if(a.r<th)discard;}
 float x=abs(vR.x);vec3 F=fur,q=vR;float nn=ln(vR*9.)-.5;
 if(pat>.5){
  if(pat<1.5){float w=sin(q.y*9.+cos(q.x*2.2)*1.6+nn*5.)*.5+.5;w=smoothstep(.55,.80,w)*smoothstep(.05,.35,x+max(0.,-q.z));if(q.y>4.3&&q.z>0.)w=smoothstep(.35,.7,sin(q.x*13.)*.5+.5);F=mix(F,F*.22,w);}
  else if(pat<2.5){vec3 g=q*2.6;vec3 i=floor(g);float r=9.;for(int k=0;k<8;k++){vec3 o=vec3(k&1,(k>>1)&1,(k>>2)&1);vec3 c=i+o;r=min(r,length(g-c-.0-.5*(vec3(h2(c.xy+c.z*7.),h2(c.yz+c.x*3.),h2(c.zx+c.y*5.))-.5)));}r*=1.+.5*nn;F=mix(F,F*.14,smoothstep(.43,.37,r)*smoothstep(.17,.23,r));F=mix(F,F*.55,smoothstep(.22,.16,r));}
  else if(pat<3.5){if(q.x>0.)F=vec3(.72,.26,.045);}
  else if(pat<4.5){float w=ln(q*7.+time*.1);F=mix(vec3(.012,.006,.05),mix(vec3(.42,.03,.36),vec3(.02,.22,.52),ln(q*4.+3.)),smoothstep(.42,.72,w));vec3 g=q*6.;vec3 i=floor(g);float s=h2(i.xy+i.z*17.);if(s>.80){float d=length(fract(g)-.5);F+=smoothstep(.22,.0,d)*(.6+.6*sin(time*3.+s*90.))*vec3(2.4);}}
  else if(pat<5.5)F=pow(hue(q.y*.20+q.x*.05-time*.12),vec3(1.6))*.75+.02;
  else if(pat<6.5){float w=sin(atan(q.x,q.z+.3)*11.+nn*5.)*.5+.5;F=mix(vec3(.07,.30,.04),vec3(.008,.07,.012),smoothstep(.45,.62,w));float in_=smoothstep(.0,.25,cr);if(in_>0.){cr=0.;vec3 R_=vec3(.86,.07,.08);vec2 g=vec2(q.x*5.,q.y*4.+floor(q.x*5.)*.5),f=fract(g)-.5;R_=mix(R_,vec3(.02,.008,.008),smoothstep(.17,.13,length(f*vec2(1.6,1.)))*step(.45,h2(floor(g))));F=mix(F,mix(vec3(.75,.85,.55),R_,smoothstep(.35,.7,in_)),in_);}}
  else if(pat<7.5)F=vec3(.012,.012,.018);
  else if(pat<8.5)F=mix(vec3(.80,.76,.70),vec3(.02,.018,.022),smoothstep(.50,.54,ln(q*4.2+1.)));
  else if(pat<9.5){vec2 g=vec2(atan(q.x,q.z)*3.2,q.y*1.7);g.x+=mod(floor(g.y),2.)*.5;vec2 f=fract(g)-.5;F=mix(F,vec3(.95,.06,.22),smoothstep(.03,-.03,heart(f*1.6)));}
  else if(pat<10.5){float w=sin(q.y*11.+sin(q.x*3.)*1.2+nn*4.);F=mix(vec3(.86,.83,.78),vec3(.012),smoothstep(-.1,.12,w));}
  else {float k=max(smoothstep(4.55,4.9,q.y),max(smoothstep(1.3,.9,q.y)*.95,smoothstep(1.35,1.75,x)*step(q.y,2.4)));k=max(k,smoothstep(1.0,.3,length(q-vec3(0.,3.4,1.5))));k=max(k,smoothstep(-1.,-1.4,q.z));F=mix(vec3(.80,.66,.48),vec3(.06,.03,.02),k);cr*=.0;}
 }
 vec3 c=mix(F,alt,cr);c*=.80+.40*b.b+.22*(a.b-.5);c=mix(c,c*c*1.2,wet*.6);
 float occ=mix(.30,1.05,vH)*mix(.35,1.,vA);if(vM.z<.03)occ=mix(.45,1.,vA);
 vec3 pk=mix(vec3(.80,.27,.30),vec3(.95,.45,.46),vA);c=mix(c,pk,smoothstep(.35,.75,bare));
 float lip=smoothstep(.02,.35,ins)*smoothstep(1.,.62,ins);c=mix(c,vec3(.36,.075,.10),smoothstep(.45,.95,ins));c=mix(c,vec3(.10,.022,.035),lip);occ=mix(occ,mix(.10,.75,vA),smoothstep(.5,1.,ins));
 vec3 T_=normalize(vC);float dk=dot(n,lk),da=dot(n,la),db=dot(n,lb);vec3 L=mix(gnd,sky,n.y*.5+.5)*1.35;L+=ck*(max(0.,dk*.72+.28)*.62);L+=ca*max(0.,da*.7+.3)*.45;L+=cb*max(0.,db*.7+.3)*.5;c*=L*occ;
 vec3 H=normalize(lk+v);float th=dot(T_,H),sp=pow(sqrt(max(0.,1.-th*th)),42.)*max(0.,dk+.25);float fz=pow(1.-max(0.,dot(n,v)),3.2);
 float hair=step(.03,vM.z);c+=hair*vH*vH*(sp*ck*.085*(.4+a.b)+fz*(cb*.30+sky*.32)*mix(F,vec3(1.),.35)*.62)*mix(.4,1.,vA)*(1.+wet);
 float g=pow(max(0.,dot(n,H)),60.);c+=(1.-hair)*(g*ck*.42*(1.+ins)+fz*sky*.18);
 gl_FragColor=vec4(c*tint,al);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`;
  const furMat = off => { const m = new T.ShaderMaterial({ uniforms: { ...U, off: { value: off || new V() } }, vertexShader: FURV, fragmentShader: FURF, extensions: { derivatives: true } }); return m; };
  const shells = (geo, n) => { const g = new T.InstancedBufferGeometry(); for (const k in geo.attributes) g.setAttribute(k, geo.attributes[k]); g.setIndex(geo.index); g.setAttribute('sh', new T.InstancedBufferAttribute(new Float32Array(Array.from({ length: 24 }, (_, i) => Math.max(0, 1 - i / (n - 1)))), 1)); g.instanceCount = n; return g; };
  const furry = (geo, off, len, o = {}) => { const p = geo.attributes.position, n = p.count, c = new Float32Array(n * 4), m = new Float32Array(n * 4); for (let i = 0; i < n; i++) { const d = o.comb ? o.comb(p.getX(i), p.getY(i), p.getZ(i)) : [0, -1, 0]; c.set([...d, 1], i * 4); m.set([o.cream || 0, 0, len / .4, 0], i * 4); } geo.setAttribute('comb', new T.BufferAttribute(c, 4)); geo.setAttribute('mask', new T.BufferAttribute(m, 4)); const M = furMat(off), k = new T.Mesh(shells(geo, o.n || 9), M); k.frustumCulled = false; return k; };

  /* ---------- the skeleton ---------- */
  const R3 = G.rig = { bones: {}, parts: {}, ready: false }, b = R3.bones; let H, root, skin, shellN = 15, geoFur;
  const EL = {}, eyes = [], lids = [], brows = [], whisk = []; let tongue, nose, teeth = [], jawG, headG, chestG, hipsG, eyeMat = [];
  R3.load = async () => {
    const buf = await fetch('assets/cat.bin').then(r => r.arrayBuffer()), n = new Uint32Array(buf, 0, 1)[0]; H = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 4, n))); const o = 4 + n, at = k => { const [p, t, w] = H.at[k], N = k === 'i' ? H.t * 3 : H.v * w; return new ({ i2: Int16Array, i1: Int8Array, u1: Uint8Array, u2: Uint16Array })[t](buf.slice(o + p, o + p + N * (t[1] === '2' ? 2 : 1))); };
    const g = new T.BufferGeometry(), P = at('p'), f = new Float32Array(H.v * 3); for (let i = 0; i < H.v; i++) for (let k = 0; k < 3; k++) f[i * 3 + k] = P[i * 4 + k] / 5000; g.setAttribute('position', new T.BufferAttribute(f, 3)); g.setAttribute('normal', new T.BufferAttribute(at('n'), 4, true)); g.setAttribute('comb', new T.BufferAttribute(at('c'), 4, true)); g.setAttribute('mask', new T.BufferAttribute(at('m'), 4, true)); g.setAttribute('skinIndex', new T.BufferAttribute(at('si'), 4)); g.setAttribute('skinWeight', new T.BufferAttribute(at('sw'), 4, true)); g.setIndex(new T.BufferAttribute(at('i'), 1));
    const L = H.bones.map(([nm, p, pos]) => { const k = new T.Bone(); k.name = nm; k.rest = new V(...pos); b[nm] = k; return k; }); H.bones.forEach(([nm, p], i) => { L[i].position.copy(L[i].rest); if (p >= 0) { L[i].position.sub(L[p].rest); L[p].add(L[i]); } L[i].home = L[i].position.clone(); });
    root = R3.root = new T.Group(); root.add(b.root); geoFur = shells(g, shellN); skin = new T.SkinnedMesh(geoFur, furMat()); skin.frustumCulled = false; root.add(skin); root.updateMatrixWorld(true); skin.bind(new T.Skeleton(L)); face(); R3.ready = true; return root;
  };
  // a group that lives on a bone but is filled with rest-pose coordinates
  const on = n => { const g = new T.Group(); g.position.copy(b[n].rest).negate(); b[n].add(g); return g; };
  const face = () => {
    headG = R3.head = on('head'); jawG = R3.jaw = on('jaw'); chestG = R3.chest = on('chest'); hipsG = R3.hips = on('hips');
    H.eye.forEach((e, i) => { const s = i ? 1 : -1, g = new T.Group(); g.position.set(...e); headG.add(g);
      const M = new T.ShaderMaterial({ uniforms: { ...U, iris: { value: new T.Color('#f2a51e') }, look: { value: new V(0, 0, 1) }, pup: { value: .5 }, glow: { value: 0 }, sw: { value: 0 } }, vertexShader: 'varying vec3 p,n,w;void main(){p=normalize(position);n=normalize(mat3(modelMatrix)*normal);vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}',
        fragmentShader: `uniform vec3 iris,look,lk,ck,sky,gnd,cb,lb,tint;uniform float pup,time,glow,sw;varying vec3 p,n,w;float h(float x){return fract(sin(x*91.7)*4375.5);}float vn(float x){float i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(h(i),h(i+1.),f);}
void main(){vec3 N=normalize(n),v=normalize(cameraPosition-w),z=normalize(look),x=normalize(cross(vec3(0,1,0),z)),y=cross(z,x);vec3 d=normalize(p);vec2 q=vec2(dot(d,x),dot(d,y));float r=length(q),a=atan(q.y,q.x);if(dot(d,z)<0.)r=2.;
 float fi=vn(a*16.+3.)*.5+vn(a*37.)*.3+vn(a*71.+r*9.)*.2;vec3 c=iris;vec3 dk=iris*iris*.32,lt=mix(iris,vec3(1.,.92,.55),.42)*1.25;float R=.80;c=mix(lt,iris,smoothstep(.18,.50,r+fi*.12));c=mix(c,dk,smoothstep(.52,.80,r+(fi-.5)*.16));c*=.62+.72*fi;c=mix(c,c*vec3(.55,.75,.35)+iris*.1,smoothstep(.30,.22,r)*.5);
 vec2 e=q/vec2(mix(.055,.44,pup),mix(.50,.46,pup));float pl=length(e);c=mix(vec3(.004,.003,.006),c,smoothstep(.93,1.06,pl));c=mix(c,vec3(.012,.008,.012),smoothstep(R-.06,R+.03,r));
 float sh=.42+.75*max(0.,dot(N,lk)*.5+.5);c*=sh*(sky*.9+ck*.55+.1);c+=iris*.55*smoothstep(.75,.2,length(q-vec2(-lk.x,-.38)*.6))*smoothstep(1.,1.1,pl)*smoothstep(R,.5,r)*ck*.35;
 vec3 rf=reflect(-v,N);c+=mix(gnd,sky,smoothstep(-.3,.6,rf.y))*pow(1.-max(0.,dot(N,v)),3.)*.55;vec3 H=normalize(lk+v);float g=smoothstep(.9715,.9755,dot(N,normalize(H+vec3(-.02,.06,0.))));c+=g*2.4;float g2=smoothstep(.992,.994,dot(N,normalize(v+vec3(.34,-.30,0.))));c+=g2*.55;c+=glow*iris*2.;
 gl_FragColor=vec4(c*tint,1.);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}` }); eyeMat.push(M); const ball = new T.Mesh(new T.SphereGeometry(H.er - .012, 40, 30), M); g.add(ball); const E = { g, ball, s, M, u: [] };
      // the lids: two furry caps that turn around the eye, each with a dark wet edge
      for (const k of [0, 1]) { const piv = new T.Group(), cg = new T.SphereGeometry(H.er + .028, 36, 14, 0, 2 * PI, 0, PI / 2 * .98); if (k) cg.rotateX(PI); const L = furry(cg, new V(...e), .05, { n: 7, comb: (x, y, z) => { const l = Math.hypot(x, y, z) || 1; return [x / l * .2, k ? 1 : -.6, .5]; } }); piv.add(L); const rim = new T.Mesh(new T.TorusGeometry(H.er + .026, .026, 8, 48).rotateX(PI / 2), new T.MeshPhysicalMaterial({ color: '#1a1018', roughness: .3, clearcoat: .6 })); piv.add(rim); g.add(piv); E.u.push(piv); }
      eyes.push(E);
      const bg = new T.CapsuleGeometry(.10, .50, 8, 18).rotateZ(PI / 2); { const p = bg.attributes.position; for (let j = 0; j < p.count; j++) { const x = p.getX(j), w = 1.15 - .55 * clamp(s * x / .35 * .5 + .5); p.setY(j, p.getY(j) * w - x * x * .7); p.setZ(j, p.getZ(j) - x * x * .35); } bg.computeVertexNormals(); } const br = furry(bg, new V(s * .7, 4.6, 1.25), .13, { n: 11, comb: () => [s * .9, .35, .1] }), bp = new T.Group(); br.material.uniforms.fur = U.brow ??= { value: new T.Color('#1c2744') }; br.material.uniforms.pat = { value: 0 }; bp.add(br); bp.position.set(s * .72, 4.62, 1.22); bp.rotation.y = s * .42; headG.add(bp); brows.push(bp);
    });
    const wetM = c => new T.MeshPhysicalMaterial({ color: c, roughness: .28, clearcoat: 1, clearcoatRoughness: .18, envMapIntensity: .7 }), gum = wetM('#c4505e'), ivory = new T.MeshPhysicalMaterial({ color: '#fff3dc', roughness: .22, clearcoat: .8 });
    { const g = new T.SphereGeometry(.2, 30, 22), p = g.attributes.position; for (let i = 0; i < p.count; i++) { let x = p.getX(i), y = p.getY(i), z = p.getZ(i); const t = clamp((y + .2) / .4); x *= .55 + .85 * t ** .8; y *= .72; z *= .75; for (const s of [-1, 1]) z -= .05 * bump(x, s * .11, .045) * bump(y, -.045, .05) * (z > 0 ? 1 : 0); p.setXYZ(i, x, y, z); } g.computeVertexNormals(); nose = R3.nose = new T.Mesh(g, wetM('#e07f8c')); nose.position.set(0, 3.62, 1.56); headG.add(nose); }
    const line = new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3([new V(0, 3.52, 1.64), new V(0, 3.38, 1.60), new V(0, 3.225, 1.55)]), 12, .017, 8), new T.MeshStandardMaterial({ color: '#2b1620', roughness: .5 })); headG.add(line);
    const tooth = (l, r) => { const g = new T.ConeGeometry(r, l, 16, 8).rotateX(PI).translate(0, -l / 2, 0), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const t = -p.getY(i) / l, k = (1 - t) > .001 ? Math.sqrt(1 - t * t * .9) / (1 - t * .92) : 1; p.setX(i, p.getX(i) * Math.min(1.9, k) * .8); p.setZ(i, p.getZ(i) * Math.min(1.9, k) * .8 - t * t * l * .22); } g.computeVertexNormals(); return g; };
    for (const s of [-1, 1]) { const f = new T.Mesh(tooth(.22, .062), ivory); f.position.set(s * .245, 3.215, 1.44); f.rotation.z = s * .06; headG.add(f); const l = new T.Mesh(tooth(.13, .045), ivory); l.position.set(s * .20, 2.90, 1.36); l.rotation.x = PI; jawG.add(l); teeth.push(f, l); }
    for (let i = 0; i < 6; i++) { const x = (i - 2.5) * .062, z = -Math.abs(x) * .25; const f = new T.Mesh(new T.SphereGeometry(.032, 12, 10), ivory); f.scale.set(.95, 1.35, .7); f.position.set(x, 3.19, 1.475 + z); headG.add(f); const l = new T.Mesh(new T.SphereGeometry(.026, 12, 10), ivory); l.scale.set(.95, 1.3, .7); l.position.set(x * .85, 2.925, 1.41 + z); jawG.add(l); }
    const arc = (y, z, w, r) => new T.TubeGeometry(new T.CatmullRomCurve3([-1, -.6, 0, .6, 1].map(u => new V(u * w, y, z - u * u * .30))), 24, r, 8); headG.add(new T.Mesh(arc(3.225, 1.43, .34, .045), gum)); jawG.add(new T.Mesh(arc(2.885, 1.37, .30, .042), gum));
    // tongue: a soft sheet with a groove, bent every frame
    { const g = new T.PlaneGeometry(1, 1, 14, 18); tongue = new T.Mesh(g, Object.assign(wetM('#e2707f'), { side: T.DoubleSide })); tongue.frustumCulled = false; const bt = G.tex(64, 64, x => { x.fillStyle = '#808080'; x.fillRect(0, 0, 64, 64); for (let i = 0; i < 90; i++) { x.fillStyle = `rgba(255,255,255,${rand(.5, .2)})`; x.beginPath(); x.arc(rand(64), rand(64), 2.2, 0, 7); x.fill(); } }, { data: 1, rep: 3 }); tongue.material.bumpMap = bt; tongue.material.bumpScale = .6; jawG.add(tongue); }
    for (const s of [-1, 1]) for (let k = 0; k < 4; k++) { const L = 1.15 - Math.abs(k - 1.5) * .12, c = new T.CatmullRomCurve3([new V(0, 0, 0), new V(s * L * .5, .05, .05), new V(s * L, -.10 + (k - 1.5) * -.02, -.12)]), g = new T.TubeGeometry(c, 14, .0125, 6), p = g.attributes.position; for (let i = 0; i < p.count; i++) { const t = Math.floor(i / 7) / 14, o = c.getPointAt(Math.min(1, t)); p.setXYZ(i, mix(p.getX(i), o.x, t * .85), mix(p.getY(i), o.y, t * .85), mix(p.getZ(i), o.z, t * .85)); } const w = new T.Mesh(g, whiskM); const h = new T.Group(); h.position.set(s * .50, 3.44 - k * .075, 1.42 - (k % 2) * .05); h.rotation.set(0, -s * .25, s * (.20 - k * .15)); h.r0 = h.rotation.clone(); h.s = s; h.k = k; h.add(w); headG.add(h); whisk.push(h); }
  };
  const whiskM = new T.MeshStandardMaterial({ color: '#ffffff', roughness: .35, envMapIntensity: .8 });
  const bendTongue = (up, out, side, tw) => { const p = tongue.geometry.attributes.position, N = 15, M = 19; for (let j = 0; j < M; j++) { const v = j / (M - 1), z = .72 + (.62 + out * .34) * v, wd = .27 * (1 - .10 * v) * Math.sqrt(Math.max(0, 1 - Math.max(0, (v - .70) / .30) ** 2.3)), ar = .05 * sin(PI * v) + up * .24 * Math.max(0, (v - .35) / .65) ** 1.6 - out * .40 * Math.max(0, (v - .60) / .40) ** 1.5; for (let i = 0; i < N; i++) { const s = -1 + 2 * i / (N - 1), a = tw * v; p.setXYZ(j * N + i, side * Math.max(0, (v - .3) / .7) ** 1.3 * .42 + wd * s, 2.90 + ar + .035 * (1 - s * s) - .042 * Math.exp(-((s / .17) ** 2)) * Math.min(1, 1.25 - v) + s * a * .1, z); } } p.needsUpdate = true; tongue.geometry.computeVertexNormals(); };

  /* ---------- channels and springs ---------- */
  const REST = { x: 0, y: 0, z: 0, yaw: 0, lean: 0, roll: 0, sq: 0, hx: 0, hy: 0, hz: 0, hrx: 0, hry: 0, hrz: 0, crx: 0, cry: 0, crz: 0, nx: 0, ny: 0, nz: 0, nrx: 0, nry: 0, nrz: 0, h0x: -1.55, h0y: 1.15, h0z: .55, h1x: 1.55, h1y: 1.15, h1z: .55, p0x: 0, p0y: 0, p0z: 0, p1x: 0, p1y: 0, p1z: 0, f0x: -.62, f0y: .26, f0z: .02, f1x: .62, f1y: .26, f1z: .02, t0: 0, t1: 0, e0: 0, e1: 0, eb0: 0, eb1: 0, jaw: 0, smile: -.35, wide: 0, puck: 0, js: 0, tup: 0, tout: 0, tside: 0, c0: 0, c1: 0, u0: .22, u1: .22, l0: .12, l1: .12, la: .12, b0: 0, b1: 0, ba: .15, gx: 0, gy: 0, pup: .45, tw: 1, tc: 0, ts: 1, wh: 0, el0: 0, el1: 0 };
  const FAST = { jaw: 34, smile: 22, wide: 26, puck: 26, js: 22, tup: 26, tout: 20, tside: 20, u0: 30, u1: 30, l0: 26, l1: 26, gx: 26, gy: 26, pup: 7, c0: 18, c1: 18, b0: 18, b1: 18, ba: 16, la: 18, x: 9, y: 16, z: 9, yaw: 9, sq: 20, nx: 13, ny: 15, nz: 13, nrx: 13, nry: 12, nrz: 11, hx: 13, hy: 15, hz: 13, e0: 16, e1: 16, eb0: 14, eb1: 14, tw: 4, tc: 5, ts: 5, wh: 14 };
  const X = {}, VV = {}, KEYS = Object.keys(REST); for (const k of KEYS) { X[k] = REST[k]; VV[k] = 0; } const W0 = {}; for (const k of KEYS) W0[k] = FAST[k] || 15;
  R3.X = X; R3.REST = REST; R3.U = U; R3.speed = 1; R3.shape = { ears: 1, eyes: 1, head: 1, belly: 0, tail: 1, fluff: 1, whisk: 1, legs: 1 };
  R3.push = (k, v) => { VV[k] += v; }; R3.snap = Tg => { for (const k of KEYS) { X[k] = Tg[k]; VV[k] = 0; } };
  const ik = (up, lo, end, tx, ty, tz, pole, s) => {             // two bones reach for a point given in the root's space
    const par = up.parent; a1.set(tx, ty, tz).applyMatrix4(b.root.matrixWorld); m1.copy(par.matrixWorld).invert(); a1.applyMatrix4(m1); a1.sub(up.position); const A = lo.home.length(), B_ = end.home.length(); let d = a1.length(); const rb = clamp(d / (A + B_), 1, 2.1); lo.position.copy(lo.home).multiplyScalar(rb); end.position.copy(end.home).multiplyScalar(rb); if (rb > 1) { a1.normalize(); up.quaternion.setFromUnitVectors(a5.copy(lo.home).normalize(), a1); a2.copy(a1).applyQuaternion(q1.copy(up.quaternion).invert()); lo.quaternion.setFromUnitVectors(a3.copy(end.home).normalize(), a2); return; } const D = clamp(d, Math.abs(A - B_) + .02, (A + B_) * .998); a1.multiplyScalar(D / (d || 1)); a2.copy(a1).normalize(); a3.copy(pole); a3.addScaledVector(a2, -a3.dot(a2)).normalize(); const c = clamp((A * A + D * D - B_ * B_) / (2 * A * D), -1, 1), h = Math.sqrt(1 - c * c); a4.copy(a2).multiplyScalar(A * c).addScaledVector(a3, A * h);
    up.quaternion.setFromUnitVectors(a5.copy(lo.home).normalize(), a3.copy(a4).normalize()); a5.copy(a1).sub(a4).applyQuaternion(q1.copy(up.quaternion).invert()).normalize(); lo.quaternion.setFromUnitVectors(a3.copy(end.home).normalize(), a5); };
  const P0 = new V(), P1 = new V(); let px = 0, py = 0, pyaw = 0, jig = 0, jv = 0, jx = 0, jxv = 0, tph = 0, blinkT = 2, blink = 0, sacT = 1, sx = 0, sy = 0, wind = new V(), earV = 0, earA = 0, first = 1;
  // one step: `Tg` holds where every part wants to be
  R3.step = (dt, Tg) => {
    if (!R3.ready) return; const n = Math.max(1, Math.ceil(dt / .012)), h = dt / n; for (const k of KEYS) { const w = W0[k] * R3.speed, t = Tg[k]; let x = X[k], v = VV[k]; for (let i = 0; i < n; i++) { v += ((t - x) * w * w - 1.7 * w * v) * h; x += v * h; } X[k] = x; VV[k] = v; } const t = G.time, S = R3.shape;
    // life that never stops: breathing, blinking, small looks around
    const br = sin(t * 2.1), bs = calm ? .4 : 1; blinkT -= dt; if (blinkT <= 0) { blink = 1; blinkT = rand(4.6, 1.8); if (Math.random() < .2) blinkT = .22; } blink = Math.max(0, blink - dt * 6.5); const bl = blink > 0 ? Math.min(1, sin(blink * PI) * 1.35) : 0; sacT -= dt; if (sacT <= 0) { sacT = rand(2.4, .5); sx = rand(.09, -.09); sy = rand(.06, -.06); }
    b.root.position.set(X.x, X.y, X.z); b.root.rotation.set(X.lean, X.yaw, X.roll, 'YXZ'); const q = clamp(X.sq, -.35, .35); b.root.scale.set(1 - q * .45, 1 + q, 1 - q * .45);
    b.hips.position.set(X.hx, b.hips.home.y + X.hy - Math.abs(X.hx) * .06 + br * .012 * bs, X.hz); b.hips.rotation.set(X.hrx, X.hry, X.hrz); b.chest.rotation.set(X.crx - br * .012 * bs, X.cry, X.crz); b.chest.scale.set(1 + br * .010, 1, 1 + br * .016);
    b.head.position.copy(b.head.home); b.head.position.x += X.nx; b.head.position.y += X.ny + br * .010; b.head.position.z += X.nz; b.head.rotation.set(X.nrx + br * .012 * bs, X.nry, X.nrz + sin(t * .7) * .012 * bs, 'YXZ'); b.head.scale.setScalar(S.head);
    b.root.updateWorldMatrix(true, false); b.hips.updateMatrixWorld(true);
    // follow-through: belly, cheeks, ears, tail and fur arrive a moment later
    const ay = (X.y + X.hy - py) / Math.max(dt, .004), ax = (X.x + X.hx + X.nx - px) / Math.max(dt, .004); py = X.y + X.hy; px = X.x + X.hx + X.nx; const yv = (X.yaw + X.hry - pyaw) / Math.max(dt, .004); pyaw = X.yaw + X.hry; if (first) { first = 0; return; }
    for (let i = 0; i < n; i++) { jv += (-jig * 210 - jv * 9 - ay * 5.5) * h; jig += jv * h; jxv += (-jx * 170 - jxv * 8 - ax * 5) * h; jx += jxv * h; earV += (-earA * 260 - earV * 11 - (VV.nrz + VV.crz) * 14) * h; earA += earV * h; } jig = clamp(jig, -.35, .35); jx = clamp(jx, -.35, .35); earA = clamp(earA, -.6, .6);
    b.belly.position.copy(b.belly.home); b.belly.position.y += jig * .42; b.belly.position.x += jx * .32; b.belly.scale.setScalar(1 + Math.abs(jig) * .10 + br * .012); U.fat.value = R3.fat + S.belly;
    [b.cheek0, b.cheek1].forEach((k, i) => { const s = i ? 1 : -1, c = Math.max(0, X['c' + i]); k.position.copy(k.home); k.position.x += s * c * .15 + jx * .10; k.position.y += jig * .12 + c * .03; k.position.z += c * .10; k.scale.setScalar(1 + c * .30); });
    b.jaw.rotation.set(.02 - .262 + X.jaw * .62 - .03, X.js * .10, 0); b.jaw.position.copy(b.jaw.home); b.jaw.position.x += X.js * .07; b.jaw.position.z += X.puck * .04; U.mo.value.set(X.smile, X.wide, X.puck, X.js);
    [b.ear0, b.ear1].forEach((k, i) => { const s = i ? 1 : -1; k.rotation.set(-X['eb' + i] * .7 - jig * .5, 0, -s * X['e' + i] * .75 - earA * .55); k.scale.setScalar(S.ears); });
    // arms and legs
    ik(b.arm0, b.fore0, b.paw0, X.h0x, X.h0y, X.h0z, a3.set(-1, -.55 + X.el0, -.7), 0); ik(b.arm1, b.fore1, b.paw1, X.h1x, X.h1y, X.h1z, a3.set(1, -.55 + X.el1, -.7), 1); b.paw0.rotation.set(X.p0x, X.p0y, X.p0z); b.paw1.rotation.set(X.p1x, X.p1y, X.p1z);
    for (const i of [0, 1]) { const f = b['foot' + i]; ik(b['leg' + i], b['shin' + i], f, X[`f${i}x`], X[`f${i}y`], X[`f${i}z`], a3.set(i ? .35 : -.35, 0, 1), i); f.parent.updateWorldMatrix(true, false); f.parent.getWorldQuaternion(q1).invert(); b.root.getWorldQuaternion(q2); f.quaternion.copy(q1).multiply(q2).multiply(q3.setFromAxisAngle(X_, X['t' + i])); }
    // tail
    tph += dt * (1.7 * X.ts); for (let i = 0; i < 7; i++) { const k = b['tail' + i], a = .5 + i * .16, w = sin(tph - i * .62) * .17 * X.tw * a - yv * .018 * (i + 1) - VV.hx * .012; k.rotation.set(X.tc * (.10 + i * .035) + cos(tph * .73 - i * .5) * .05 * X.tw, w * .8, w); k.scale.setScalar(i ? 1 : S.tail); }
    // eyes
    const gx = clamp(X.gx + sx, -1, 1), gy = clamp(X.gy + sy, -1, 1); eyes.forEach((E, i) => { const s = E.s; E.g.scale.setScalar(S.eyes); E.M.uniforms.look.value.set(gx * .55 - s * .10, gy * .42 - .02, 1).normalize(); E.M.uniforms.pup.value = clamp(X.pup, .02, 1); const u = Math.max(X['u' + i], bl * 1.0), l = Math.max(X['l' + i], bl * .25); E.u[0].rotation.set(mix(-1.02, .60, clamp(u, -.25, 1.05)) + .02, s * .10, 0); E.u[0].rotation.z = 0; E.u[0].rotateZ(-s * X.la * 1.0); E.u[1].rotation.set(mix(.98, -.46, clamp(l, -.2, 1)), s * .10, 0); E.u[1].rotateZ(s * X.la * .15); });
    brows.forEach((B, i) => { const s = i ? 1 : -1; B.position.set(s * (.72 - Math.max(0, X.ba) * .10), 4.60 + X['b' + i] * .24 - Math.max(0, X.ba) * .10, 1.24 + X['b' + i] * -.05); B.rotation.z = s * X.ba * .62; });
    whisk.forEach(w => { w.rotation.x = w.r0.x; w.rotation.y = w.r0.y + w.s * (X.wh * .4 + X.smile * -.10); w.rotation.z = w.r0.z + w.s * (jig * .8 + X.smile * .10 + sin(t * 1.3 + w.k) * .015 + X.wh * .1) - earA * .4; w.scale.set(S.whisk, 1, 1); }); nose.scale.set(1 + X.wh * .12, 1 - X.wh * .10, 1);
    bendTongue(X.tup, X.tout, X.tside, X.js * .6); U.fluff.value = S.fluff * (R3.fluff ?? 1); wind.set(clamp(-ax * .05 - yv * .02, -.7, .7), clamp(-ay * .045, -.6, .6), clamp(-VV.z * .04, -.5, .5)); U.wind.value.lerp(wind, 1 - Math.exp(-dt * 9)); U.time.value = t;
  };
  // fewer fur layers when he is small on screen, and on slower phones (G.lite goes up when frames take too long)
  G.lite = 0; R3.quality = () => R3.shells(Math.max(6, (G.stage?.on ? 18 : 12) - G.lite * 3));
  // in the dark only his eyes can be seen
  R3.dark = v => { R3.isDark = !!v; for (const g of [headG, jawG, chestG, hipsG]) for (const o of g.children) if (!eyes.some(E => E.g === o)) o.visible = !v; for (const k in G.cat.items) for (const g of G.cat.items[k].g) g.visible = !v; };
  R3.fat = 0; R3.fluff = 1; R3.eyes = eyes; R3.PATS = PATS; R3.shells = n => { shellN = n; const a = geoFur.attributes.sh; for (let i = 0; i < 24; i++) a.array[i] = Math.max(0, 1 - i / (n - 1)); a.needsUpdate = true; geoFur.instanceCount = n; };
  R3.colour = (f, p, iris) => { const gone = f === 'none'; if (gone) f = ''; for (const o of [skin, ...eyes.flatMap(E => E.u.map(u => u.children[0])), ...brows]) o.visible = !gone; U.fur.value.set(f || '#3a5080'); U.brow.value.set(f || '#3a5080').multiplyScalar(.34); U.pat.value = Math.max(0, PATS.indexOf(p || 'plain')); for (const m of eyeMat) m.uniforms.iris.value.set(iris || '#f2a51e'); };
  R3.lights = (L, k = 1) => { if (!L) return; const d = (o, u) => u.value.copy(o.position).normalize(); d(L.key, U.lk); d(L.a, U.la); d(L.b, U.lb); U.ck.value.copy(L.key.color).multiplyScalar(L.key.intensity * k); U.ca.value.copy(L.a.color).multiplyScalar(L.a.intensity * k); U.cb.value.copy(L.b.color).multiplyScalar(L.b.intensity * k); U.sky.value.copy(L.h.color).multiplyScalar(L.h.intensity * k); U.gnd.value.copy(L.h.groundColor).multiplyScalar(L.h.intensity * k); };
}
