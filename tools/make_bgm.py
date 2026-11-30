# 챙김24 릴스용 자작 배경음 (외부 음원 없이 직접 합성: 저작권 문제 없음)
import numpy as np, subprocess, sys
from scipy.signal import butter, sosfilt
SR=44100; BPM=84; BEAT=60/BPM; BAR=4*BEAT
def midi(n): return 440*2**((n-69)/12)
def env(n, a, r):
    e=np.ones(n); ai=int(a*SR); ri=int(r*SR)
    e[:ai]=np.linspace(0,1,ai); e[-ri:]*=np.linspace(1,0,ri); return e
def lp(x, fc): return sosfilt(butter(2, fc, 'low', fs=SR, output='sos'), x)
chords=[[48,55,64,71],[45,52,60,67],[41,48,57,64],[43,50,59,62]]  # Cmaj7 Am7 Fmaj7 G6
bars=len(chords)*2; total=int(bars*BAR*SR)+SR*2
out=np.zeros((total,2))
rng=np.random.default_rng(24)
for b in range(bars):
    ch=chords[b%4]; t0=int(b*BAR*SR); n=int(BAR*SR*1.15); t=np.arange(n)/SR
    pad=sum(np.sin(2*np.pi*midi(m)*t)+0.6*np.sin(2*np.pi*midi(m)*1.003*t) for m in ch)/len(ch)
    pad=lp(pad*env(n,0.6,0.9),1400)*0.16
    seg=out[t0:t0+n]; seg[:,0]+=pad[:len(seg)]; seg[:,1]+=pad[:len(seg)]
    bass=np.sin(2*np.pi*midi(ch[0]-12)*t[:int(BAR*SR)])*env(int(BAR*SR),0.02,0.6)*0.18
    out[t0:t0+len(bass),:]+=bass[:,None]
    arp=[ch[1]+12,ch[2]+12,ch[3]+12,ch[2]+12,ch[1]+24,ch[3]+12,ch[2]+12,ch[3]+12]
    for k,m in enumerate(arp):
        s=t0+int(k*BEAT/2*SR); ln=int(0.9*SR); tt=np.arange(ln)/SR
        note=(np.sin(2*np.pi*midi(m)*tt)+0.3*np.sin(2*np.pi*midi(m)*2*tt))*np.exp(-tt*4.5)*0.07
        pan=0.5+0.3*np.sin(k); e=min(s+ln,total)-s
        out[s:s+e,0]+=note[:e]*(1-pan); out[s:s+e,1]+=note[:e]*pan
    for k in range(4):
        s=t0+int(k*BEAT*SR); ln=int(0.12*SR)
        hat=lp(rng.standard_normal(ln),6000)*np.exp(-np.arange(ln)/SR*40)*0.025
        out[s:s+ln,:]+=hat[:,None]
out=out[:int(bars*BAR*SR)]
fade=int(1.5*SR); out[-fade:]*=np.linspace(1,0,fade)[:,None]; out[:int(0.3*SR)]*=np.linspace(0,1,int(0.3*SR))[:,None]
out/=np.abs(out).max()/0.85
pcm=(out*32767).astype('<i2').tobytes()
dst=sys.argv[1]
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','s16le','-ar',str(SR),'-ac','2','-i','pipe:0','-af','loudnorm=I=-18:TP=-2','-c:a','aac','-b:a','160k',dst],input=pcm,check=True)
print(dst, round(len(out)/SR,1),'s')
