"""Record every line in src/lines.js and src/wardrobe.js as Sir Reginald: a natural British read, then turned into a cat.

  pip install kokoro-onnx soundfile scipy numpy      (and ffmpeg)
  KOKORO_DIR=/folder/with/the/model python3 tools/voice.py

The two model files are kokoro-v1.0.int8.onnx and voices-v1.0.bin, from github.com/thewh1teagle/kokoro-onnx (releases,
model-files-v1.0). Writes assets/sound/say/*.mp3 and src/voice.js (file, length and mouth shapes of each line). Lines that are
already recorded are skipped: to record one again, delete its mp3.
"""
import numpy as np, soundfile as sf, subprocess, sys, os
SITE=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D=os.environ.get('KOKORO_DIR','.')
from scipy.signal import butter, sosfilt, resample_poly
from kokoro_onnx import Kokoro
K=None
def tts(t,voice='bm_fable',speed=.95):
    global K
    K=K or Kokoro(D+'/kokoro-v1.0.int8.onnx',D+'/voices-v1.0.bin'); st=K.get_voice_style(voice) if isinstance(voice,str) else sum(w*K.get_voice_style(v) for v,w in voice); a,sr=K.create(t,voice=st,speed=speed,lang='en-gb'); return np.asarray(a,float),sr
def ff(a,sr,flt):
    sf.write('/tmp/v_in.wav',a,sr); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/v_in.wav','-af',flt,'-ar',str(sr),'/tmp/v_out.wav'],check=True); return sf.read('/tmp/v_out.wav')[0]
def env(a,sr,ms=25):
    n=int(sr*ms/1000); return np.sqrt(np.convolve(a*a,np.ones(n)/n,'same'))
def cat(a,sr,pitch=1.22,purr=.5,gr=.25):
    a=a/np.abs(a).max()*.8
    a=ff(a,sr,f'asetrate={int(sr*pitch)},aresample={sr},atempo={1/pitch:.4f}')            # smaller throat and higher voice, same speed
    e=env(a,sr); t=np.arange(len(a))/sr
    n=np.random.default_rng(3).normal(size=len(a)); nz=sosfilt(butter(2,[180,900],'band',fs=sr,output='sos'),n); am=(.5+.5*np.sin(2*np.pi*26*t))**3
    pr=nz*am; pr/=np.abs(pr).max(); a=a*(1-gr*.5+gr*.5*np.sin(2*np.pi*27*t))+pr*purr*(.03+.22*e/e.max())   # a purr that rumbles under the words
    a=ff(a,sr,'highpass=f=110,equalizer=f=2900:t=q:w=1.1:g=3.5,equalizer=f=900:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,alimiter=limit=.92')
    return a/np.abs(a).max()*.9
import json, re
L=json.loads(subprocess.check_output(['node','-e',f"console.log(JSON.stringify(require('{SITE}/src/lines.js')))"]))
MOOD={'rage':(1.08,1.12),'laugh':(1.0,1.32),'streak':(1.08,1.3),'feast':(1.08,1.3),'swat':(1.1,1.28),'half':(.98,1.26),'lose':(.92,1.16),'wow':(1.05,1.28),'king':(.88,1.2),'idle':(.85,1.18),'wake':(1.1,1.28),'intro':(.92,1.17),'lesson':(.95,1.17)}
W=json.loads(subprocess.check_output(['node','-e',f"console.log(JSON.stringify(require('{SITE}/src/wardrobe.js')))"]))
jobs=[(k,i,t,'r') for k,a in L['LINES'].items() for i,t in enumerate(a)]+[('t_'+k,i,t,'r') for k,a in L['TASTES'].items() for i,t in enumerate(a)]+[('o_'+k,0,t,'r') for k,t in L['TOYS'].items()]+[('q_'+k,i,t,'q') for k,a in L['SQUEAKS'].items() for i,t in enumerate(a)]
jobs+=[(f'w_{s}_{k}_',0,v['t'],'r') for s,g in W['WARDROBE'].items() for k,v in g['list'].items()]+[('f_'+k,i,t,'r') for k,a in W['FITTING'].items() for i,t in enumerate(a)]
jobs+=[(f's_{k}_{e}',0,v[e],'r') for k,v in W['SHAPE'].items() for e in('lo','hi')]+[('g_'+k,i,t,'r') for k,a in W['STAGE'].items() for i,t in enumerate(a)]
jobs+=[('n_'+k,i,t,'r') for k,a in L['NOISES'].items() for i,t in enumerate(a)]
MOOD.update({'n_hit':(1.25,1.34),'g_hit2':(1.1,1.2),'g_hit3':(1.1,1.14),'g_ko':(.78,1.16),'n_laugh':(1.12,1.34),'n_cry':(.92,1.30),'n_rage':(1.0,1.02),'n_dance':(1.1,1.3),'n_yawn':(.72,1.12),'n_jump':(1.05,1.4),'n_spin':(1.05,1.4),'n_effort':(1.0,1.1),'n_sulk':(.95,1.1),'n_belly':(.8,1.15),'n_scratch':(.85,1.25)})
os.makedirs(SITE+'/assets/sound/say',exist_ok=True); out={}; old={}
try: old=json.loads(open(SITE+'/src/voice.js').read().split('=',1)[1].rsplit(';',1)[0])
except Exception: pass
def spoken(t):
    t=re.sub(r'\b[A-Z]{2,}\b',lambda m:m.group(0).capitalize(),t).replace('’',"'").replace('…',', ').replace('?!','?').replace('Ptoo.','Puh too!').replace('Purr-fect','Purrfect').replace('I am Sir Reginald','I am Sir, Reginald')
    return re.sub(r'\bHa ha ha!','Hah, hah, hah, hah!',re.sub(r'\bHa ha!','Hah, hah, hah!',t)).replace('Hee hee!','Hee, hee, hee!')
# Real laughs and sobs: a voice that reads "ha ha" sounds like reading. So one long vowel of his is cut into short breaths, each starting with an
# h and falling in pitch, with the rhythm and melody of a laugh. (vowel, seconds between, [pitch of each ha], how long the last one rings, wobble)
VOWEL={}
def vowel(v):
    if v not in VOWEL:
        a,sr=tts({'a':'Aaaaaaah.','e':'Ehhhhhh.','i':'Eeeeeeee.','u':'Oooooooh.'}[v],'bm_fable',.55); e=env(a,sr,60); n=int(.42*sr); k=max(range(0,len(a)-n,400),key=lambda j:e[j:j+n].min()); w=a[k:k+n].copy(); f=int(.06*sr); w=w/(env(w,sr,50)+1e-3)*.3; body=w[f:-f]; x=w.copy(); r=np.linspace(0,1,f)
        for _ in range(5): x=np.concatenate([x[:-f],x[-f:]*(1-r)+w[:f]*r,w[f:]])
        VOWEL[v]=(x,sr)
    return VOWEL[v]
RECIPE={'n_laugh0':('a',.172,[1.0,1.16,1.10,1.02,.95,.88],.20,0),'n_laugh1':('e',.150,[.92,.96,.92,.88,.84],.16,0),'n_laugh2':('i',.128,[1.18,1.30,1.26,1.20,1.24,1.14,1.06],.16,0),'n_laugh3':('a',.225,[.74,.82,.92,1.0,1.10],.42,0),'n_laugh4':('a',.150,[1.05,1.22,1.18,1.12,1.16,1.05,.96,.88],.22,0),'n_cry0':('a',.33,[1.05,1.18,1.12],.95,1),'n_cry1':('u',.36,[1.10,1.16,1.06,.98],.70,1)}
def giggle(name):
    v,gap,P,last,sob=RECIPE[name]; x,sr=vowel(v); R=np.random.default_rng(len(name)+ord(name[-1])); out=np.zeros(int((gap*len(P)+last+.5)*sr)); t0=.02
    if name=='n_laugh4': n=int(.12*sr); out[:n]+=sosfilt(butter(2,[900,5200],'band',fs=sr,output='sos'),R.normal(size=n))*np.exp(-np.linspace(0,5,n))*.22; t0=.17      # pff!
    for j,p in enumerate(P):
        end=j==len(P)-1; d=(last if end else gap*(.80 if sob else .66)); n=int(d*sr); u=np.linspace(0,1,n); f=p*((1.10-.22*u) if not sob else (.94+.16*np.sin(np.pi*u**.7)-.16*u)); f=f*(1+(.035 if sob else .012)*np.sin(2*np.pi*(6.5 if sob else 11)*u*d+j)); pos=np.cumsum(f)+R.integers(0,int(.1*sr)); y=np.interp(pos,np.arange(len(x)),x)
        a=np.minimum(1,u*d/.022)*(1-u)**(.55 if end else .8)*(1-.12*j/len(P)); h=int(.060*sr); br=sosfilt(butter(2,[600,4200],'band',fs=sr,output='sos'),R.normal(size=n+h)); be=np.concatenate([np.linspace(0,1,h)**1.5,np.exp(-np.linspace(0,6,n))])*.10+np.concatenate([np.zeros(h),np.full(n,.016)*(1-u)]); s=int((t0+j*gap*(1+R.uniform(-.05,.05)))*sr); seg=br*be; seg[h:]+=y*a; out[s:s+len(seg)]+=seg[:len(out)-s]
    # the breath he takes afterwards
    s=int((t0+(len(P)-1)*gap+last+.10)*sr); n=min(len(out)-s,int(.26*sr)); q=np.linspace(0,1,n); out[s:s+n]+=sosfilt(butter(2,[1200,5200],'band',fs=sr,output='sos'),R.normal(size=n))*np.sin(np.pi*q)**1.4*(.055 if not sob else .10); return out,sr
for n,(k,i,t,who) in enumerate(jobs):
    f=f'{k}{i}'; p=f'{SITE}/assets/sound/say/{f}.mp3'
    if os.path.exists(p) and old.get(t,{}).get('f')==f: out[t]=old[t]; continue
    sp,pi=MOOD.get(k,MOOD.get({'rage':'rage','laugh':'laugh','dance':'streak','cry':'king','sad':'king','joy':'half'}.get(next((v['f'] for g in W['WARDROBE'].values() for v in g['list'].values() if v['t']==t),''),''),(.96,1.2))); a,sr=giggle(f) if f in RECIPE else tts(spoken(t),'bm_fable' if who=='r' else ('bf_emma' if i%2 else 'bf_lily'),sp if who=='r' else 1.0)
    e=env(a,sr,20); on=np.where(e>e.max()*.02)[0]; a=a[max(0,on[0]-int(.02*sr)):on[-1]+int(.06*sr)]
    if who=='r': b=cat(a,sr,pi,.22,.08) if k in('intro','lesson') else cat(a,sr,pi)
    else: b=ff(a/np.abs(a).max()*.8,sr,f'asetrate={int(sr*1.75)},aresample={sr},atempo=0.72,highpass=f=250,alimiter=limit=.9'); b/=np.abs(b).max()
    b=b*.9; b[-int(.03*sr):]*=np.linspace(1,0,int(.03*sr)); sf.write('/tmp/say.wav',b,sr); subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/say.wav','-ac','1','-ar','24000','-b:a','48k',p],check=True)
    e=env(b,sr,45); h=sr//24; m=''.join(str(int(min(3,max(0,round((e[min(len(e)-1,j*h+h//2)]/e.max())**.7*3.4-.35))))) for j in range(max(1,len(b)//h))); out[t]={'f':f,'d':round(len(b)/sr,2),'m':m}; print(n+1,'/',len(jobs),f,round(len(b)/sr,2),flush=True)
    open(SITE+'/src/voice.js','w').write('// Made by tools/voice.py: file, length and mouth shapes of every spoken line\nconst VOICE = '+json.dumps(out,ensure_ascii=False)+';\n')
open(SITE+'/src/voice.js','w').write('// Made by tools/voice.py: file, length and mouth shapes of every spoken line\nconst VOICE = '+json.dumps(out,ensure_ascii=False)+';\n')
