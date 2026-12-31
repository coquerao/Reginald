"""Six looping soundtracks + sound effects, played with GeneralUser GS and mixed with numpy."""
import numpy as np, tinysoundfont as T, subprocess, random, os, sys
from scipy.signal import fftconvolve, butter, sosfilt
SR=44100; SF=os.environ.get('SOUNDFONT','GeneralUser-GS.sf2'); OUT=os.environ.get('SOUND_OUT','/tmp/reginald-sound'); os.makedirs(OUT,exist_ok=True)
N={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
def n(s):
    if isinstance(s,(int,np.integer)): return int(s)
    p=N[s[0]]; i=1
    while s[i] in '#b': p+=1 if s[i]=='#' else -1; i+=1
    return p+12*(int(s[i:])+1)
rng=np.random.default_rng(7)
def ir(sec,bright=6000):
    L=int(sec*SR); t=np.arange(L)/SR; x=rng.standard_normal((L,2))*np.exp(-t*6.5/sec)[:,None]
    x=sosfilt(butter(2,[180,bright],'band',fs=SR,output='sos'),x,axis=0); x[:int(.012*SR)]*=.2
    return x/np.sqrt((x**2).sum(0))
class Song:
    def __init__(s,bpm,beats): s.bpm=bpm; s.beats=beats; s.L=int(beats*60/bpm*SR); s.tr={}
    def track(s,name,prog,vol=1,pan=0,rev=.2,bank=0,lp=None,hp=None): s.tr[name]=dict(p=prog,b=bank,v=vol,pan=pan,rev=rev,ev=[],lp=lp,hp=hp)
    def add(s,name,beat,note,dur=1,vel=90,hum=.008):
        s.tr[name]['ev'].append((beat+random.gauss(0,hum),n(note),dur,int(max(1,min(127,vel+random.gauss(0,3))))))
    def seq(s,name,beat,step,notes,vel=90,dur=None,hum=.006):
        for i,x in enumerate(notes):
            if x is None or x=='-': continue
            for q in (x if isinstance(x,(list,tuple)) else [x]): s.add(name,beat+i*step,q,dur or step*.95,vel,hum)
    def render(s,t):
        syn=T.Synth(samplerate=SR,gain=0); i=syn.sfload(SF); ch=9 if t['b']==128 else 0
        syn.program_select(ch,i,t['b'],t['p'])
        ev=[]
        for b,k,d,v in t['ev']:
            a=int(max(0,b)*60/s.bpm*SR); ev+=[(a,1,k,v),(a+int(d*60/s.bpm*SR),0,k,0)]
        ev.sort(); out=[];pos=0
        for a,on,k,v in ev:
            if a>pos: out.append(np.frombuffer(bytes(syn.generate(a-pos)),np.float32).reshape(-1,2).copy()); pos=a
            syn.noteon(ch,k,v) if on else syn.noteoff(ch,k)
        out.append(np.frombuffer(bytes(syn.generate(int(4*SR))),np.float32).reshape(-1,2).copy())
        return np.concatenate(out)
    def mix(s,extra=None,rsec=2.2,drive=1.0,side=None):
        L=s.L; dry=np.zeros((L*2+SR*8,2)); wet=dry.copy()
        for nm,t in s.tr.items():
            x=s.render(t); x=x[:len(dry)].astype(float)
            if t['lp']: x=sosfilt(butter(2,t['lp'],'low',fs=SR,output='sos'),x,axis=0)
            if t['hp']: x=sosfilt(butter(2,t['hp'],'high',fs=SR,output='sos'),x,axis=0)
            r=np.sqrt((x**2).mean())+1e-9; x*=t['v']*.06/r   # level each part by loudness
            if side and nm in side:
                bt=60/s.bpm*SR; ph=(np.arange(len(x))%bt)/bt; x*=(.35+.65*np.clip(ph*2.4,0,1))[:,None]
            g=np.array([np.cos((t['pan']+1)*np.pi/4),np.sin((t['pan']+1)*np.pi/4)])*1.414; x=x*g
            dry[:len(x)]+=x; wet[:len(x)]+=x*t['rev']
        R=ir(rsec); w=np.stack([fftconvolve(wet[:,c],R[:,c])[:len(dry)] for c in(0,1)],1); y=dry+w
        z=np.zeros((L,2))
        for a in range(0,len(y),L): c=y[a:a+L]; z[:len(c)]+=c      # wrap tails so the loop is seamless
        if extra is not None: z+=extra(L)
        z=sosfilt(butter(2,32,'high',fs=SR,output='sos'),np.concatenate([z,z]),axis=0)[L:]
        z/=np.sqrt((z**2).mean())/.13; z=np.tanh(z*drive)/np.tanh(drive)*.92
        return z/max(1,abs(z).max()/.95)
def save(name,z,loop=True,br='112k'):
    if loop: k=int(.2*SR); z=np.concatenate([z[-k:],z,z[:k]])
    p=f'/tmp/{name}.wav'; import scipy.io.wavfile as w; w.write(p,SR,(np.clip(z,-1,1)*32767).astype(np.int16))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p,'-b:a',br,f'{OUT}/{name}.mp3'],check=True)
META={}
def noise_bed(L,lo,hi,amp,mod=.1):
    x=rng.standard_normal((L*2,2)); x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x,axis=0)[L:]
    f=int(SR*.5); r=np.linspace(0,1,f)[:,None]; x[:f]=x[:f]*np.sqrt(r)+x[-f:]*0+rng.standard_normal((f,2))*0
    x/=np.sqrt((x**2).mean()); k=max(1,round(L/SR*mod)); return x*amp*(1+.35*np.sin(2*np.pi*k*np.arange(L)/L))[:,None]

def sun():
    s=Song(80,48); random.seed(1)
    s.track('ep',4,1.0,-.15,.35); s.track('pad',89,.6,0,.5); s.track('bell',8,1.0,.3,.8); s.track('mb',10,.5,-.35,.9)
    s.track('bass',33,1.05,0,.05,lp=900); s.track('dr',32,.75,0,.12,bank=128,lp=7000); s.track('harp',46,.45,.45,.7)
    ch=[('F2',['A3','C4','E4','G4']),('E2',['G3','B3','D4','F#4']),('D2',['F3','A3','C4','E4']),('C2',['E3','G3','B3','D4']),
        ('Bb1',['D3','F3','A3','C4']),('A1',['G3','C4','E4','A4']),('D2',['F3','A3','C4','E4']),('G1',['F3','A3','B3','E4']),
        ('F2',['A3','C4','E4','G4']),('G2',['B3','D4','F4','A4']),('E2',['G3','B3','D4','G4']),('C2',['E3','G3','D4','G4'])]
    for i,(b,c) in enumerate(ch):
        t=i*4; s.seq('pad',t,4,[c],55,4); s.seq('ep',t,1,[c],72,1.6); s.seq('ep',t+2.5,1,[c[1:]],58,1)
        s.add('bass',t,b,1.4,92); s.add('bass',t+1.75,n(b)+12,.4,66); s.add('bass',t+2.5,n(b)+7,1.2,80)
        for q in range(4): s.add('dr',t+q+.5,42,.2,44); s.add('dr',t+q,42,.2,58)
        s.add('dr',t+.75 if i%2 else t+1.5,42,.1,34); s.add('dr',t,36,.3,96); s.add('dr',t+2.5,36,.3,82); s.add('dr',t+1,38,.3,70); s.add('dr',t+3,38,.3,76)
        if i%4==3: s.add('dr',t+3.5,38,.2,42); s.add('dr',t+3.75,38,.2,52)
        s.seq('harp',t+2,.25,[x for x in c]+[n(c[0])+12],50,.8)
    m=[(0,'E5',1.5),(1.5,'G5',.5),(2,'C6',2),(4.5,'B5',.5),(5,'A5',.5),(5.5,'F#5',1.5),(8,'E5',1),(9,'A5',.5),(9.5,'C6',1.5),(12,'B5',1),(13,'G5',1),(14,'D5',2),
       (16,'F5',1.5),(17.5,'A5',.5),(18,'D6',2),(20.5,'C6',.5),(21,'E6',1),(22,'C6',1.5),(24,'A5',1),(25,'C6',.5),(25.5,'E6',1.5),(28,'D6',1),(29,'B5',1),(30,'G5',2),
       (32,'E5',.5),(32.5,'G5',.5),(33,'C6',.5),(33.5,'E6',1.5),(36,'D6',.5),(36.5,'B5',.5),(37,'G5',.5),(37.5,'A5',1.5),(40,'G5',.5),(40.5,'B5',.5),(41,'D6',1),(42,'G6',1.5),(44,'E6',1),(45,'D6',1),(46,'C6',2)]
    for b,k,d in m: s.add('bell',b,k,d,80,.012);
    for b,k,d in m[::2]: s.add('mb',b+.5,n(k)+12 if n(k)<84 else k,d,48)
    return s.mix(lambda L:noise_bed(L,3000,9000,.0022),2.8,1.1)

def jelly():
    s=Song(122,64); random.seed(2)
    s.track('bass',38,1.15,0,.03,lp=2600); s.track('clav',7,.55,.35,.12); s.track('pl',12,1.1,-.2,.3); s.track('dr',24,1.05,0,.06,bank=128); s.track('ep',5,.7,-.3,.25); s.track('st',50,.38,.1,.5,hp=400); s.track('gl',9,.5,.25,.6)
    ch=[('F1',['Ab3','C4','Eb4','G4']),('Bb1',['Ab3','D4','F4','G4']),('Eb1',['G3','Bb3','D4','F4']),('C1',['G3','Bb3','E4','Ab4'])]
    for i in range(16):
        b,c=ch[i%4]; r=n(b)+12; t=i*4
        for q,o,d,v in[(0,0,.4,105),(.75,0,.2,85),(1.5,12,.3,95),(2.25,0,.2,80),(2.75,10,.2,84),(3,12,.3,96),(3.5,7,.3,88)]: s.add('bass',t+q,r+o,d,v,.002)
        for q in range(4): s.add('dr',t+q,36,.2,112,.001); s.add('dr',t+q+.5,46,.2,74,.002)
        for q in(1,3): s.add('dr',t+q,39,.2,86,.002); s.add('dr',t+q,38,.2,60,.002)
        for q in range(16): s.add('dr',t+q*.25,42,.1,[60,34,48,38][q%4],.002)
        if i%4==3:
            for q,k in[(3.25,50),(3.5,47),(3.75,43)]: s.add('dr',t+q,k,.2,80,.002)
        for q in(.5,1.25,2.5,3.25): s.seq('ep',t+q,1,[c],82,.28)
        if i>=4:
            for q in(.25,.5,1.75,2.25,3,3.75): s.add('clav',t+q,n(c[1])+(12 if q in(1.75,3.75) else 0),.15,78)
        if i>=8: s.seq('st',t,4,[[n(x)+12 for x in c[1:]]],64,3.8)
    A=['C5','-','Eb5','F5','-','G5','-','F5', 'Ab5','-','G5','F5','-','D5','-','-', 'Bb4','-','D5','F5','-','G5','-','Bb5','Ab5','G5','-','E5','-','C5','-','-']
    B=['C6','-','Bb5','G5','-','Eb5','F5','G5','F5','-','D5','F5','-','Ab5','G5','-','G5','-','F5','D5','-','Bb4','D5','F5','E5','-','G5','Bb5','-','C6','-','-']
    for i,p in enumerate([A,A,B,B]):
        s.seq('pl',i*16,.5,p,96,.4,.003)
        if i in(1,3): s.seq('gl',i*16,.5,[n(x)+12 if x!='-' else '-' for x in p],70,.4,.003)
    return s.mix(None,1.4,1.35,side=('st','ep'))

def snail():
    s=Song(138,48*1.0); random.seed(3)   # waltz, 16 bars of 3
    s.track('tuba',58,1.0,-.05,.12); s.track('acc',21,.55,.3,.25); s.track('uke',24,.8,-.35,.2); s.track('cl',71,1.15,.1,.3); s.track('gl',9,.4,-.2,.5); s.track('dr',40,.55,0,.15,bank=128); s.track('wh',79,.45,.2,.45); s.track('piz',45,.6,-.1,.3)
    ch=[('G2',['B3','D4','G4']),('G2',['B3','D4','G4']),('C2',['C4','E4','G4']),('G2',['B3','D4','G4']),('E2',['B3','E4','G4']),('A2',['C4','E4','A4']),('D2',['A3','D4','F#4']),('D2',['A3','C4','F#4']),
        ('G2',['B3','D4','G4']),('B2',['B3','D#4','F#4']),('C2',['C4','E4','G4']),('C2',['C4','Eb4','G4']),('G2',['B3','D4','G4']),('E2',['G#3','D4','E4']),('A2',['C4','E4','G4']),('D2',['A3','C4','F#4'])]
    for i,(b,c) in enumerate(ch):
        t=i*3; s.add('tuba',t,n(b),1.1,92);
        if i%2: s.add('tuba',t+2,n(b)+(-5 if n(b)>40 else 7),.7,70)
        for q in(1,2): s.seq('uke',t+q,1,[c],84 if q==1 else 72,.4); s.add('dr',t+q,38,.2,44); s.seq('acc',t+q,1,[c],60,.45)
        s.add('dr',t,36,.2,80); s.add('dr',t+1.5,42,.1,36); s.add('dr',t+2.5,42,.1,36); s.add('piz',t,n(b)+24,.4,76)
    m=[(0,'D5',1),(1,'G5',1),(2,'A5',1),(3,'B5',1.5),(4.5,'A5',.5),(5,'G5',1),(6,'E5',1),(7,'G5',1),(8,'C6',1),(9,'B5',2.6),(12,'G5',1),(13,'F#5',.5),(13.5,'G5',.5),(14,'B5',1),(15,'A5',1.5),(16.5,'G5',.5),(17,'E5',1),(18,'F#5',1),(19,'A5',1),(20,'D6',1),(21,'C6',1.5),(22.5,'A5',.5),(23,'F#5',1),
       (24,'B5',1),(25,'G5',1),(26,'D5',1),(27,'D#5',1),(28,'F#5',1),(29,'B5',1),(30,'C6',1.5),(31.5,'B5',.5),(32,'A5',1),(33,'G5',1),(34,'Eb5',1),(35,'G5',1),(36,'D6',1.5),(37.5,'B5',.5),(38,'G5',1),(39,'G#5',1),(40,'B5',1),(41,'E6',1),(42,'D6',.5),(42.5,'C6',.5),(43,'B5',.5),(43.5,'A5',.5),(44,'E5',1),(45,'F#5',1),(46,'A5',1),(47,'C6',.9)]
    for b,k,d in m: s.add('cl',b,n(k)-12 if 0 else k,d*.92,86);
    for b,k,d in m[23:]: s.add('wh',b,n(k)+12,d*.8,64)
    for b,k,d in m[::3]: s.add('gl',b,n(k)+12,d,58)
    return s.mix(None,1.6,1.15)

def plink():
    s=Song(100,48); random.seed(4)
    s.track('kal',108,1.0,-.25,.45); s.track('mar',12,.8,.3,.35); s.track('vib',11,.6,0,.6); s.track('bass',32,.95,0,.08); s.track('pad',89,.5,0,.5); s.track('fl',75,.9,.15,.7); s.track('dr',0,.6,.05,.25,bank=128); s.track('harp',46,.5,-.45,.6)
    ch=[('D2',['F#4','A4','D5','E5']),('B1',['D4','F#4','A4','E5']),('G2',['D4','G4','B4','F#5']),('A1',['E4','A4','B4','C#5']),('D2',['F#4','A4','D5','E5']),('F#2',['C#4','F#4','A4','E5']),('G2',['D4','G4','B4','D5']),('A1',['E4','G4','B4','D5']),
        ('B1',['D4','F#4','B4','C#5']),('G2',['D4','F#4','B4','D5']),('E2',['G4','B4','D5','F#5']),('A1',['E4','A4','C#5','E5'])]
    for i,(b,c) in enumerate(ch):
        t=i*4; s.seq('pad',t,4,[c[:3]],50,4); s.seq('kal',t,.5,[c[0],c[2],c[1],c[3],c[2],c[1],c[3],c[2]],84,.9)
        s.seq('mar',t,.75,[c[1],c[3],c[0],c[2],c[1],None],70,.5); s.add('bass',t,b,1.4,88); s.add('bass',t+1.5,n(b)+7,.8,70); s.add('bass',t+2.5,n(b)+12,1,78)
        for q in range(8): s.add('dr',t+q*.5,70,.1,38 if q%2 else 54)
        for q,k,v in[(0,64,72),(.75,62,50),(1.5,63,64),(2,64,58),(2.75,62,54),(3.25,63,62),(3.5,63,50)]: s.add('dr',t+q,k,.2,v)
        if i%2: s.seq('harp',t+2,.25,[n(x)+12 for x in c]+[n(c[0])+24],52,1.2)
    m=[(2,'A5',1),(3,'B5',.5),(3.5,'D6',2.5),(8,'F#5',1),(9,'A5',.5),(9.5,'B5',2),(12.5,'A5',.5),(13,'E5',2.5),(18,'A5',.5),(18.5,'D6',.5),(19,'E6',.5),(19.5,'F#6',2.4),(24,'E6',.5),(24.5,'D6',.5),(25,'B5',2),(28,'A5',1),(29,'B5',2.5),
       (33,'D6',1),(34,'C#6',.5),(34.5,'B5',1.5),(37,'F#5',.5),(37.5,'A5',.5),(38,'B5',2),(40.5,'D6',.5),(41,'F#6',.5),(41.5,'E6',2),(44.5,'C#6',.5),(45,'E6',.5),(45.5,'A5',2)]
    for b,k,d in m: s.add('fl',b,k,d,74); s.add('vib',b,n(k)-12,d,62)
    def rain(L):
        x=noise_bed(L,900,7000,.006,.2)
        for _ in range(int(L/SR*7)):
            a=rng.integers(0,L-4000); f=rng.uniform(1200,3400); t=np.arange(1800)/SR; d=np.sin(2*np.pi*f*t*(1+t*4))*np.exp(-t*130)*rng.uniform(.004,.016); p=rng.uniform(.2,.8); x[a:a+1800]+=d[:,None]*[1-p,p]
        return x
    return s.mix(rain,2.6,1.05)

def moons():
    s=Song(88,48); random.seed(5)
    s.track('oud',24,1.0,-.2,.3); s.track('dul',15,.6,.35,.5); s.track('dk',69,1.1,.05,.75); s.track('str',49,.6,0,.6); s.track('bass',43,.7,0,.3); s.track('dr',48,.55,0,.4,bank=128); s.track('pc',0,.75,.1,.3,bank=128); s.track('harp',46,.45,.4,.7); s.track('ch',91,.35,0,.7)
    # D phrygian dominant / D minor colours
    ch=[('D2',['D3','A3','D4']),('D2',['D3','A3','D4']),('Eb2',['Eb3','Bb3','G3']),('D2',['D3','A3','F#3']),('G2',['G3','Bb3','D4']),('C2',['C3','G3','Eb4']),('Bb1',['Bb2','F3','D4']),('A1',['A2','E3','C#4']),
        ('D2',['D3','A3','F4']),('Bb1',['Bb2','F3','D4']),('Eb2',['Eb3','G3','Bb3']),('D2',['D3','F#3','A3'])]
    for i,(b,c) in enumerate(ch):
        t=i*4; s.seq('str',t,4,[c],58,4); s.seq('ch',t,4,[[n(x)+12 for x in c]],50,4); s.add('bass',t,n(b),3.6,76)
        k=[n(c[0]),n(c[1]),n(c[0])+12,n(c[1]),n(c[2]),n(c[1]),n(c[0])+12,n(c[1])]
        s.seq('oud',t,.5,k,82,.8); s.add('oud',t+3.75,k[2],.2,60)
        for q,kk,v in[(0,64,92),(.5,62,44),(1,62,70),(1.5,64,74),(2,62,46),(2.5,64,60),(3,62,76),(3.5,62,44),(3.75,62,40)]: s.add('pc',t+q,kk,.3,v)
        if i%4==0: s.add('dr',t,36,1,80)
        for q in(1,3): s.add('pc',t+q,54,.2,38)
        if i>=4: s.seq('dul',t+2,.25,[k[2]+12,k[4]+12,k[1]+12,k[2]+12],56,.6)
        if i%4==3: s.seq('harp',t+1,.25,['D4','Eb4','F#4','G4','A4','Bb4','C5','D5'],56,1)
    m=[(4,'A4',1.5),(5.5,'Bb4',.5),(6,'A4',.5),(6.5,'G4',.5),(7,'F#4',1),(8,'G4',2),(10,'Bb4',.5),(10.5,'A4',.5),(11,'G4',.5),(11.5,'F#4',.5),(12,'D4',3),(16,'D5',1.5),(17.5,'C5',.5),(18,'Bb4',1),(19,'A4',.5),(19.5,'G4',.5),(20,'G4',1),(21,'C5',1),(22,'Eb5',1.8),(24,'D5',1.5),(25.5,'C5',.5),(26,'Bb4',1.5),(28,'A4',1),(29,'C#5',1),(30,'E5',1.8),
       (32,'F5',1.5),(33.5,'E5',.5),(34,'D5',1.5),(36,'D5',.5),(36.5,'C5',.5),(37,'Bb4',2),(39,'A4',.5),(39.5,'G4',.5),(40,'G4',1),(41,'Bb4',.5),(41.5,'A4',.5),(42,'G4',1),(43,'F#4',1),(44,'D4',3.5)]
    for b,k,d in m: s.add('dk',b,k,d*.97,82,.012)
    return s.mix(lambda L:noise_bed(L,200,900,.004,.25),3.4,1.05)

def fox():
    s=Song(112,48); random.seed(6)   # 16 bars of 3
    s.track('pno',0,1.0,-.1,.35,lp=5200); s.track('piz',45,.75,.25,.3); s.track('gl',9,.45,-.3,.7); s.track('str',48,.7,0,.6); s.track('harp',46,.55,.4,.6); s.track('vc',42,.6,-.2,.4); s.track('bell',14,.0001,0,.1); s.track('dr',40,.35,0,.3,bank=128); s.track('koto',107,.4,-.35,.4)
    ch=[('Bb1',['D4','F4','A4']),('A1',['C4','F4','A4']),('G1',['Bb3','D4','A4']),('F1',['A3','C4','G4']),('Eb2',['G3','Bb3','F4']),('D2',['A3','C4','F4']),('C2',['G3','Bb3','Eb4']),('F1',['A3','Bb3','Eb4']),
        ('Bb1',['D4','F4','A4']),('D2',['C4','F#4','A4']),('G1',['Bb3','D4','F4']),('Bb1',['D4','F4','Ab4']),('Eb2',['G3','Bb3','D4']),('Eb2',['Gb3','Bb3','C4']),('Bb1',['F3','Bb3','D4']),('F1',['A3','C4','Eb4'])]
    for i,(b,c) in enumerate(ch):
        t=i*3; s.add('pno',t,n(b)+12,2.8,72); s.seq('pno',t,.5,[None,c[0],c[1],c[2],c[1],c[0]],58,1.2); s.seq('str',t,3,[c],52,3); s.add('vc',t,n(b)+12,2.9,62)
        for q in(1,2): s.seq('piz',t+q,1,[[n(c[0])+12,n(c[2])]],66,.3)
        s.add('dr',t+1,42,.1,40); s.add('dr',t+2,42,.1,44); s.add('dr',t,36,.2,50)
        if i%4==3: s.seq('harp',t,.25,[n(x)+o for o in(0,12,24) for x in c]+[n(c[0])+36],54,1)
    m=[(0,'F5',1),(1,'D5',.5),(1.5,'F5',.5),(2,'Bb5',1),(3,'A5',2),(5,'F5',1),(6,'G5',1),(7,'D5',.5),(7.5,'G5',.5),(8,'A5',1),(9,'C6',2.5),(12,'Bb5',1),(13,'G5',.5),(13.5,'F5',.5),(14,'Eb5',1),(15,'F5',2),(17,'A5',1),(18,'G5',1),(19,'Eb5',.5),(19.5,'D5',.5),(20,'C5',1),(21,'D5',.5),(21.5,'Eb5',.5),(22,'F5',2),
       (24,'F5',.5),(24.5,'Bb5',.5),(25,'D6',2),(27,'C6',1),(28,'A5',1),(29,'F#5',1),(30,'G5',.5),(30.5,'Bb5',.5),(31,'D6',1.8),(33,'F6',1.5),(34.5,'Eb6',.5),(35,'D6',1),(36,'Bb5',1),(37,'G5',1),(38,'D6',1),(39,'C6',1.5),(40.5,'Bb5',.5),(41,'Gb5',1),(42,'F5',1),(43,'Bb5',1),(44,'D6',1),(45,'C6',2.8)]
    for b,k,d in m: s.add('pno',b,k,d*1.05,84,.012)
    for b,k,d in m:
        if b>=24: s.add('gl',b,n(k)+12 if n(k)<86 else k,d,56); s.add('koto',b,n(k)-12,d,56)
    return s.mix(lambda L:noise_bed(L,300,1400,.0022,.12),3.0,1.05)

# ------------ sound effects
def tone(prog,notes,sec,bank=0,vel=100):
    syn=T.Synth(samplerate=SR,gain=0); i=syn.sfload(SF); ch=9 if bank==128 else 0; syn.program_select(ch,i,bank,prog); ev=[]
    for t,k,d in notes: ev+=[(int(t*SR),1,n(k)),(int((t+d)*SR),0,n(k))]
    ev.sort(); out=[];p=0
    for a,on,k in ev:
        if a>p: out.append(np.frombuffer(bytes(syn.generate(a-p)),np.float32).reshape(-1,2).copy()); p=a
        syn.noteon(ch,k,vel) if on else syn.noteoff(ch,k)
    out.append(np.frombuffer(bytes(syn.generate(max(1,int(sec*SR)-p))),np.float32).reshape(-1,2).copy()); x=np.concatenate(out)[:int(sec*SR)].astype(float); return x/(abs(x).max()+1e-9)
def st(x): return np.repeat(x[:,None],2,1)
def tt(s): return np.arange(int(s*SR))/SR
def sweep(f0,f1,s,k=6,h=0):
    t=tt(s); f=f0*(f1/f0)**(t/s); p=2*np.pi*np.cumsum(f)/SR; return st((np.sin(p)+h*np.sin(2*p))*np.exp(-t*k))
def nz(s,lo,hi,k=8,att=.002):
    t=tt(s); x=sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),rng.standard_normal((len(t),2)),axis=0); x/=abs(x).max(); return x*np.exp(-t*k)[:,None]*np.clip(t/att,0,1)[:,None]
def lay(sec,*p):
    o=np.zeros((int(sec*SR),2))
    for at,g,x in p: a=int(at*SR); m=min(len(x),len(o)-a); o[a:a+m]+=x[:m]*g
    return o
def fx(name,x,rev=.18,rs=1.2):
    R=ir(rs); x=np.concatenate([x,np.zeros((int(rs*.7*SR),2))]); w=np.stack([fftconvolve(x[:,c],R[:,c])[:len(x)] for c in(0,1)],1); y=x+w*rev; y/=abs(y).max()/.82
    k=int(.15*SR); y[-k:]*=np.linspace(1,0,k)[:,None]; save(name,y,False,'96k')
def click(f,s=.05): t=tt(s); return st(np.sin(2*np.pi*f*t)*np.exp(-t*90))
def sfx():
    fx('sun1',lay(.7,(0,.8,sweep(620,150,.22,14)),(.17,1,sweep(170,95,.3,16)),(.17,.35,click(900))))
    fx('sun2',lay(1.0,(0,.7,sweep(240,720,.12,10,.3)),(.06,1,tone(10,[(0,'E5',.5),(.0,'B5',.5)],.9)),(.02,.3,nz(.12,2000,8000,40))),.35)
    fx('sun3',lay(1.9,*[(i*.13,.6+.07*i,lay(.8,(0,1,tone(8,[(0,k,.5)],.8)),(0,.35,sweep(200+60*i,600+90*i,.1,14)))) for i,k in enumerate(['C5','D5','E5','G5','A5','C6','E6'])]),.4,1.8)
    fx('sun4',lay(3.2,(0,.9,sweep(60,900,.7,.2)*np.linspace(0,1,int(.7*SR))[:,None]**2),(.7,1.3,sweep(150,34,1.4,2.6,.4)),(.7,.8,nz(1.8,120,5000,2.6)),(.72,.8,tone(46,[(i*.045,k,1.5) for i,k in enumerate(['F4','A4','C5','E5','G5','C6','E6','G6','C7'])],2.4)),(.72,.5,tone(52,[(0,'F4',1.6),(0,'C5',1.6),(0,'E5',1.6),(0,'G5',1.6)],2.4))),.5,2.4)
    fx('jel1',lay(.6,(0,1,sweep(300,520,.09,9)*1),(.08,.8,sweep(520,280,.11,9)),(.19,.5,sweep(330,460,.12,14))),.1)
    fx('jel2',lay(.8,(0,.6,nz(.28,3500,12000,14)),(0,.5,sweep(1800,3600,.16,10)),(.1,.8,sweep(420,130,.16,14)),(.14,.5,nz(.16,300,1400,22))),.15)
    fx('jel3',lay(1.3,(0,1.0,tone(12,[(0,'F5',.3),(.09,'Ab5',.3),(.18,'C6',.3),(.27,'F6',.6)],1.2)),(.27,.8,tone(9,[(0,'F6',.7),(0,'C7',.7)],1)),(0,.6,sweep(150,60,.2,14))),.3)
    fx('jel4',lay(1.0,(0,1,sweep(360,120,.5,3,.3)*st(1+.5*np.sin(2*np.pi*13*tt(.5)))),(.42,.8,sweep(170,70,.25,12)),(.44,.4,nz(.2,300,1500,18))),.12)
    fx('sna1',lay(.7,(0,.5,tone(115,[(0,'C5',.3)],.5)),(.0,.9,sweep(210,110,.12,24)),(.02,.4,nz(.08,400,2500,50)),(.09,.4,tone(115,[(0,'G5',.2)],.4))),.15)
    fx('sna2',lay(1.5,(0,1,tone(21,[(0,'G4',.25),(0,'B4',.25),(.22,'C5',.25),(.22,'E5',.25),(.44,'D5',.7),(.44,'G5',.7),(.44,'B4',.7)],1.4)),(.44,.5,tone(9,[(0,'G6',.8)],1)),(.44,.5,tone(0,[(0,49,1)],1,128,70))),.25)
    t=tt(1.1); fx('sna3',lay(1.3,(0,.8,st(np.sin(2*np.pi*np.cumsum(150+45*np.sin(2*np.pi*2.6*t)+20*np.sin(2*np.pi*11*t))/SR)*np.sin(np.pi*t/1.1)*.8+.3*sosfilt(butter(2,[500,1200],'band',fs=SR,output='sos'),np.sign(np.sin(2*np.pi*np.cumsum(70+30*np.sin(2*np.pi*2.6*t))/SR)))*np.sin(np.pi*t/1.1)))),.15)
    fx('sna4',lay(1.5,(0,.8,sweep(1500,260,.85,.4)),(.85,1,sweep(140,60,.2,14)),(.86,.6,nz(.3,300,3000,14)),(.93,.5,tone(115,[(0,'E5',.2),(.1,'B4',.2),(.17,'G4',.2)],.6))),.15)
    for i,(p,k) in enumerate([(108,'D5'),(12,'A4')]): fx(f'pli{i+1}',lay(1.0,(0,1,tone(p,[(0,k,.8)],.9)),(0,.4,sweep(1400,2600,.05,30)),(.0,.4,sweep(260,140,.12,24))),.4)
    fx('pli3',lay(1.2,(0,1,tone(75,[(0,'D5',.12),(.13,'F#5',.12),(.26,'A5',.5)],1.1)),(0,.3,nz(.4,800,3000,8,.05))),.4)
    fx('pli4',lay(2.8,*[(i*.15,.8,tone([108,12,11,46][i%4],[(0,k,1.2)],1.6)) for i,k in enumerate(['D5','F#5','A5','D6','E6','F#6','A6','D7'])],(1.2,.7,tone(46,[(i*.03,k,1.5) for i,k in enumerate(['D4','A4','D5','F#5','A5','D6'])],1.6))),.5,2.2)
    fx('moo1',lay(.9,(0,.7,nz(.5,1200,7000,7,.08)),(.06,.5,sweep(2400,3600,.35,6)),(.32,.9,nz(.12,150,1200,30))),.35,1.8)
    fx('moo2',lay(1.4,(0,.6,nz(.6,150,900,4,.12)),(.45,1,sweep(120,48,.35,9)),(.45,.8,nz(.35,120,1800,14)),*[(.62+.09*i+.02*i*i,.4,nz(.05,800,4000,70)) for i in range(5)]),.4,1.8)
    fx('moo3',lay(2.2,(0,.7,tone(14,[(0,'D5',1.6)],2)),(.0,.7,tone(46,[(0,'D4',1),(.08,'A4',1),(.16,'D5',1.4)],2)),(0,.35,tone(91,[(0,'D4',1.4),(0,'A4',1.4)],2))),.6,2.6)
    fx('moo4',lay(3.4,(0,1.1,sweep(75,42,1.3,2)),(0,.7,tone(48,[(0,'D3',2.2),(0,'A3',2.2),(0,'D4',2.2),(0,'F#4',2.2),(0,'A4',2.2)],3)),*[(.12*i,.7,tone(15,[(0,k,1)],1.6)) for i,k in enumerate(['D5','Eb5','F#5','A5','D6'])],(.6,.6,tone(14,[(0,'D5',2),(0,'A5',2)],2.6))),.6,2.8)
    crk=lambda s,nn,lo=1500,hi=9000: lay(s,*[(rng.uniform(0,s*.8),rng.uniform(.2,1),nz(.02,lo,hi,200)) for _ in range(nn)],(0,.35,nz(s*.95,lo,hi,3/s,.02)))
    fx('fox1',lay(.6,(0,1,crk(.42,42)),(.36,.8,click(700,.04)),(.36,.6,nz(.05,300,3000,70))),.12)
    fx('fox2',lay(.7,*[(i*.13,.8,nz(.09,900,5000,45)) for i in range(4)],*[(i*.13,.35,click(240,.06)) for i in range(4)]),.15)
    fx('fox3',lay(1.5,(0,.5,crk(.2,14)),(.12,1,tone(9,[(0,'F5',.3),(.11,'Bb5',.3),(.22,'D6',.8)],1.3)),(.12,.6,tone(45,[(0,'Bb4',.2),(.22,'D5',.3)],1))),.35)
    fx('fox4',lay(3.0,(0,.8,crk(.9,90)),(.9,.7,click(320,.08)),(.95,.9,tone(46,[(i*.06,k,1.5) for i,k in enumerate(['Bb3','F4','Bb4','D5','F5','A5','D6','F6','Bb6'])],2)),(.95,.7,tone(9,[(.3,'D6',1),(.42,'F6',1),(.54,'Bb6',1)],2)),(.95,.4,tone(48,[(0,'Bb3',1.4),(0,'F4',1.4),(0,'D5',1.4)],2))),.5,2.4)
if __name__=='__main__':
    import json
    for nm,f in[('sun',sun),('jelly',jelly),('snail',snail),('plink',plink),('moons',moons),('fox',fox)]:
        z=f(); save(nm,z); META[nm]=round(len(z)/SR,4); print(nm,META[nm],'peak %.2f rms %.3f'%(abs(z).max(),np.sqrt((z**2).mean())),flush=True)
    sfx(); json.dump(META,open(OUT+'/meta.json','w'))
    for f in sorted(os.listdir(OUT)): print(f,os.path.getsize(f'{OUT}/{f}')//1024,end='K  ')
