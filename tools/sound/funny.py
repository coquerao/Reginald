"""Silly voices: a source-filter singer (saw through moving vowel formants), used for meows, giggles and sneezes."""
import music as m, numpy as np, random, sys
from scipy.signal import butter, sosfilt
SR=m.SR
VOW={'i':(300,2300,3000),'e':(480,1900,2600),'a':(820,1250,2700),'o':(480,820,2500),'u':(320,700,2300),'n':(260,1100,2200)}
def bp(x,f,bw): return sosfilt(butter(1,[max(60,f-bw/2),min(SR/2-100,f+bw/2)],'band',fs=SR,output='sos'),x)
def sing(f0,sec,vowels,amp=None,vib=(5.5,.012),breath=.05,scale=1.0):
    """f0: list of (time 0..1, Hz); vowels: list of (time 0..1, vowel)"""
    n=int(sec*SR); u=np.linspace(0,1,n); t=np.arange(n)/SR
    f=np.exp(np.interp(u,[a for a,_ in f0],[np.log(b) for _,b in f0]))*(1+vib[1]*np.sin(2*np.pi*vib[0]*t)*np.clip(u*3,0,1))
    ph=np.cumsum(f)/SR; src=sum(np.sin(2*np.pi*k*ph)/k**.9*(k*f<SR*.42) for k in range(1,26))+breath*m.rng.standard_normal(n)*3
    ks=[a for a,_ in vowels]; out=np.zeros(n)
    for i,(a,v) in enumerate(vowels):
        w=np.interp(u,ks,[1.0 if j==i else 0. for j in range(len(ks))]) if len(ks)>1 else np.ones(n)
        F=[q*scale for q in VOW[v]]; y=bp(src,F[0],130)+.75*bp(src,F[1],170)+.35*bp(src,F[2],260)+.04*src; out+=y*w
    e=np.interp(u,*zip(*(amp or [(0,0),(.08,1),(.75,.85),(1,0)]))); out*=e; return out/(abs(out).max()+1e-9)
hz=lambda k:440*2**((m.n(k)-69)/12)
def meow(k,sec,up=1.0): h=hz(k); return sing([(0,h*.86),(.18,h),(.7,h*up),(1,h*.8)],sec,[(0,'n'),(.12,'i'),(.38,'a'),(.72,'o'),(1,'u')],[(0,0),(.1,.7),(.35,1),(.75,.8),(1,0)],scale=1.12)
def gig(k,sec=.11): h=hz(k); return sing([(0,h*1.12),(1,h*.88)],sec,[(0,'i'),(1,'e')],[(0,0),(.12,1),(1,0)],breath=.2,scale=1.3)
def ah(k,sec): h=hz(k); return sing([(0,h*.8),(1,h*1.25)],sec,[(0,'a'),(1,'a')],[(0,0),(.7,.8),(.93,1),(1,0)],breath=.35)
def choo(k,sec=.55):
    h=hz(k); n=int(sec*SR); t=np.arange(n)/SR; z=sosfilt(butter(2,[1700,8500],'band',fs=SR,output='sos'),m.rng.standard_normal(n)); z/=abs(z).max(); z*=np.exp(-t*9)*np.clip(t/.004,0,1)
    v=sing([(0,h*1.5),(.25,h*1.15),(1,h*.5)],sec,[(0,'i'),(.2,'u'),(1,'u')],[(0,0),(.12,.2),(.22,1),(1,0)],breath=.2); return z*1.0+v*.75
def put(L,z,at,x,g,pan=0):
    a=int(at); k=np.array([np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4)])*1.414
    for i0 in range(0,len(x),L): 
        idx=(a+i0+np.arange(min(L,len(x)-i0)))%L; z[idx]+=x[i0:i0+L][:,None]*k*g
def verb(z,wet,rs):
    from scipy.signal import fftconvolve
    R=m.ir(rs); L=len(z); y=np.stack([fftconvolve(np.concatenate([z[:,c]]*2),R[:,c])[L:2*L] for c in(0,1)],1); return z+y*wet
def jelly_voice(L):
    b=60/122*SR; z=np.zeros((L,2)); q=.21
    # the critic meows the hook in the second half, with a sulky last word
    B=[('C6',0,1),('Bb5',1,.5),('G5',1.5,1),('Eb5',2.5,.5),('F5',3,.5),('G5',3.5,.5),('F5',4,1),('D5',5,.5),('F5',5.5,1),('Ab5',6.5,.5),('G5',7,1),('G5',8,1),('F5',9,.5),('D5',9.5,1),('Bb4',10.5,.5),('D5',11,.5),('F5',11.5,.5),('E5',12,1),('G5',13,.5),('Bb5',13.5,1),('C6',14.5,1.3)]
    for k,t,d in B: put(L,z,(48+t)*b,meow(m.n(k)-12,max(.2,d*60/122*.98)),q,.1)
    for i,k in enumerate(['G5','G5','A5','G5','F5']): put(L,z,(31+i*.22)*b,gig(k),.12,-.4)
    put(L,z,(15)*b,meow('G4',.42,.7),.17,.5)
    return verb(z,.18,1.0)
def snail_voice(L):
    b=60/138*SR; z=np.zeros((L,2))
    put(L,z,42*b,ah('A3',.42),.13,.1); put(L,z,43.6*b,ah('C4',.5),.17,.1); put(L,z,45*b,choo('D4'),.42,.1)
    for i,k in enumerate(['A5','F#5','D5']): put(L,z,(45.9+i*.35)*b,sing([(0,hz(k)*1.1),(1,hz(k)*.7)],.42,[(0,'u'),(.3,'i'),(1,'i')],vib=(8,.03),scale=1.35),.055,[-.6,0,.6][i])
    return verb(z,.2,1.2)
S=lambda x:m.st(x)
def run():
    o=m.Song.mix
    m.Song.mix=lambda s,extra=None,*a,**k:o(s,jelly_voice,*a,**k); z=m.jelly(); m.save('jelly',z); print('jelly',len(z)/SR)
    m.Song.mix=lambda s,extra=None,*a,**k:o(s,snail_voice,*a,**k); z=m.snail(); m.save('snail',z); print('snail',len(z)/SR)
    m.Song.mix=o
    m.fx('jel5',m.lay(1.0,*[(i*.115+.004*i*i,.9-.06*i,S(gig(k))) for i,k in enumerate(['G5','A5','G5','B5','A5','G5','E5'])]),.12)
    m.fx('jel6',m.lay(1.5,(0,1,S(sing([(0,300),(.2,340),(.55,250),(1,150)],1.15,[(0,'n'),(.15,'e'),(.45,'a'),(.8,'o'),(1,'u')],vib=(6,.02),breath=.12,scale=1.08))),(1.12,.5,m.nz(.25,500,2500,12,.02))),.12)
    m.fx('sna5',m.lay(2.5,(0,.45,S(ah('A3',.42))),(.6,.7,S(ah('C4',.62))),(1.42,1.25,S(choo('D4',.7))),(1.44,.5,m.sweep(160,50,.4,8))),.25)
    m.fx('sna6',m.lay(1.7,*[(i*.16,.8-.12*i,S(sing([(0,hz(k)),(.25,hz(k)*1.35),(1,hz(k)*.62)],.95,[(0,'u'),(.22,'i'),(1,'i')],vib=(9,.03),scale=1.35))) for i,k in enumerate(['A5','F5','D5'])]),.25)
run()
