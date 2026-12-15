import numpy as np, soundfile as sf, re,io,base64,os,mido,subprocess
from scipy import signal as s
from pedalboard import Reverb,Compressor,Limiter,Pedalboard
from functools import lru_cache
from pathlib import Path
S=48000;N=S*90;rand=np.random.default_rng(2099)
names='acoustic_grand_piano music_box electric_guitar_clean cello string_ensemble_1 electric_bass_pick distortion_guitar violin'.split()
def setup():
 Path('samples').mkdir(exist_ok=True)
 for name in names:
  if not Path('samples/'+name).exists():subprocess.run(['curl','-fsSL','--retry','3','https://gleitz.github.io/midi-js-soundfonts/FluidR3_GM/'+name+'-mp3.js','-o','samples/'+name],check=True)
@lru_cache(None)
def bank(i):return re.findall('base64,([^"]+)',open('samples/'+names[i]).read())
@lru_cache(None)
def sample(i,n):
 a,h=sf.read(io.BytesIO(base64.b64decode(bank(i)[n-21])),dtype='float32')
 if a.ndim>1:a=a.mean(axis=1)
 a=a[np.argmax(abs(a)>.004*max(abs(a))):]
 a=s.resample_poly(a,S,h)
 return a/max(abs(a))
def filt(a,f,k='low'):return s.sosfilt(s.butter(2,f,k,fs=S,output='sos'),a,axis=0).astype('f')
def drum(i):
 t=np.arange(S*2)/S;w=rand.normal(size=len(t));sin=lambda p:np.sin(6.283185*p)
 if i==36:return .94*np.tanh(1.7*sin(49*t+2.5*(1-np.exp(-50*t)))*np.exp(-14*t))+.16*w*np.exp(-500*t)
 if i in [38,40]:return (.65*sin(192*t+.47*(1-np.exp(-95*t)))+.22*sin(330*t))*np.exp(-23*t)+.38*filt(w,[900,12000],'bandpass')*np.exp(-14*t)
 if i<50 and i not in (42,46,49):return sin((i-35)*14*t+.8*(1-np.exp(-60*t)))*np.exp(-10*t)+w*.1*np.exp(-60*t)
 return filt(w,6200 if i!=49 else 3700,'high')*.35*np.exp(-t*{42:55,46:10,49:2.8,51:6}[i])
def build():
 setup();mix=np.zeros((N,2),'f');mid=mido.MidiFile(ticks_per_beat=480)
 mid.add_track().append(mido.MetaMessage('set_tempo',tempo=400000))
 events=[[] for _ in range(10)]
 def add(i,b,p,d,v,pan=0):events[i].append((b,p,d,v,pan))
 # bass, inner voice, colours
 chords=[(38,53,57,60,64),(34,53,57,62,65),(29,53,57,60,67),(36,52,55,62,67),(31,53,58,62,69),(33,52,55,61,64),(33,53,57,60,64),(36,52,55,58,62)]
 seq='010201'+'01320145'+'1423050345'+'1320134506321345'+'1045'+'132013450630'
 hook=[[74,81,84,88,89,88],[86,84,81,79,81],[77,81,84,86,84,81],[79,76,79,81,85,88],[89,88,86,84,81],[84,86,88,91,88,84],[82,81,79,77,79],[81,85,88,91,93]]
 for j,z in enumerate(seq):
  b=j*4;r,*c=chords[int(z)]; big=24<=j<40 or 44<=j<55; soft=j in (0,1,22,23,40,41,42,55)
  for k,n in enumerate([r+12]+c):add(0,b+k*.033,n,5,.24 if not k else .145,(k-2)*.18)
  if j<54:
   for k,h in enumerate([1,2,3,2,0,1,3,2]):
    if not soft or k in [3,6]:add(2 if 5<j<22 or big else 0,b+.5*k+.01,c[h]+12,1.55,.14 if k%2 else .18,.46)
  if j>=2 and j!=23:
   for k,n in enumerate(c[:3]):add(4,b-.16,n,4.8,.23 if big else .15,k*.65-.65)
   add(3,b,r+12,4.2,.24,-.3)
  if big:
   for side in [-1,1]:
    for k in [0,1.5,2.5,3.5]:
     for n in [r+12,r+19]:add(6,b+k+side*.018,n,1.62 if not k else .91,.15,side*.88)
  if big or j in [2,3,4,5,20,21,43]:
   line=hook[(j-24 if j<44 else j-44)%8]
   pos=([0,.75,1.5,2,2.75,3.5] if len(line)==6 else [0,1,1.5,2.75,3.5])+[4]
   for k,n in enumerate(line):
    for i in [0,7,1]:
     if i==7 and not big:continue
     add(i,b+pos[k],n-(12 if i==7 or (i==0 and j<22) else 0),pos[k+1]-pos[k]+(.16 if i==7 else 1.3),[.25,.106,0,0,0,0,0,.29][i],-.18)
  elif j%2==0 or j==55:
   for k,n in enumerate([74,81,84,88,89] if j!=55 else [76,81]):
    add(1,b+[0,1.5,2,3.5,4][k],n,4,.14,-.35)
  if soft:continue
  for k in range(8 if big else 4):add(5,b+k*(.5 if big else 1),r+(12 if k==5 else 0),.49 if big else .94,.45)
  D=lambda a,n,v,p=0:add(8,b+a,n,.2,v,p)
  for k in ([0,.75,1.5,2,2.5,3.5] if big and j%2 else [0,1.5,2.5] if j<14 else [0,1.5,2,3.5]):D(k,36,.77)
  for k in ([2] if 6<=j<14 else [1,3]):D(k,38,.64);D(k-.25,40,.09)
  for k in range(8):D(k/2,46 if k==7 or big and k%2==0 else 42,.23 if k%2 else .34,.28)
  if j in [2,6,14,18,24,28,32,36,44,48,52,54]:D(0,49,.48,-.52)
  if j in [5,13,17,21,27,31,35,39,43,47,51,54]:
   for k,n in enumerate([38,38,48,45,43,38]):D(2.5+k*.25,n,.31+k*.045,k*.22-.6)
 for i,t in enumerate([3.2,9.6,22.4,35.2,38.4,44.8,57.6,64,70.4,83.2,86.4]):
  add(9,t/.4,0,2,.18)
 for i,ev in enumerate(events):
  title=(names+['drums','transitions'])[i];track=mid.add_track(title);notes=[];buf=np.zeros_like(mix)
  if i<8:track.append(mido.Message('program_change',program=[0,10,27,42,48,34,30,40][i],channel=i))
  for b,n,d,v,p in ev:
   if i!=9:
    for on,t in [(1,b),(0,b+d)]:notes.append((max(0,round(t*480)),on,n,int(min(127,v*223))))
   a=max(0,int(S*(b*.4+rand.normal()*(.002 if i>=5 else .007))))
   if i==9:
    t=np.arange(S*2)/S;wave=filt(rand.normal(size=len(t)),[190,3200],'bandpass')*np.exp(-abs(t-.8)*5)+np.sin(330*t)*.42*np.exp(-abs(t-.8)*13);a-=int(.8*S)
   else:wave=drum(n) if i==8 else sample(i,n)[:int(d*.4*S)]
   l=min(N-a,len(wave));w=wave[:l].copy();h=min(l,S//(7 if i!=5 else 55));w[-h:]*=np.linspace(1,0,h)
   buf[a:a+l]+=w[:,None]*(v*rand.uniform(.87,1.08)*np.sqrt([1-p,1+p]))
  prev=0
  for t,on,n,v in sorted(notes):track.append(mido.Message('note_on' if on else 'note_off',note=n,velocity=v,time=t-prev,channel=9 if i==8 else i));prev=t
  buf=filt(buf,[75,300,120,70,170,32,115,230,30,70][i],'high')
  if i in [0,1,2,3,4,7,8]:
   buf=Reverb(room_size=.67,wet_level=.045 if i==8 else .22,dry_level=.67,damping=.57)(buf.T,S).T
  if i in [1,2,7]:buf[14400:]+=buf[:-14400,::-1]*.24
  if i in [5,6]:buf=np.tanh(buf*1.6)*.83
  sf.write('out/'+title+'.flac',buf*.45,S,subtype='PCM_24');mix+=buf*[.83,.72,.86,.73,.85,.95,1.65,1.7,.68,1.5][i]
  print(title,np.std(buf),flush=True)
 mid.save('out/zero.mid')
 mix[-S:]*=np.linspace(1,0,S)[:,None]
 mix=Pedalboard([Compressor(threshold_db=-12,ratio=2,attack_ms=18,release_ms=130),Limiter(threshold_db=-3,release_ms=85)])(mix.T*.33,S).T*.78
 sf.write('out/mix.wav',mix,S,subtype='PCM_24')
if __name__=='__main__':build()
