"""Score, typing, transitions, and closed captions. All audio runs on the render host."""
import json, numpy as np, soundfile as sf
from scipy.signal import butter,sosfilt
from pathlib import Path
voice,sr=sf.read('voice.wav')
assert sr==48000 and len(voice)==52*sr
timing=json.loads(Path('timing.json').read_text())
music=np.zeros(len(voice))
fx=np.zeros(len(voice))
rng=np.random.default_rng(42)

def note(track,at,hz,vol,duration=.24,bend=0,kind='tone'):
    t=np.arange(int(sr*duration))/sr
    phase=2*np.pi*(t*hz+bend*t*t/2)
    if kind=='tone':
        y=np.sin(phase)+.17*np.sin(phase*2)+.04*np.sin(phase*3)
    else:
        y=sosfilt(butter(2,[hz,hz*2],fs=sr,btype='bandpass',output='sos'),rng.normal(size=len(t)))
    env=(1-np.exp(-700*t))*np.exp(-5*t/duration)*np.minimum(1,(duration-t)*130)
    ix=round(sr*at)
    track[ix:ix+len(y)]+=vol*(y*env)[:len(track)-ix]

for i in range(104):
    t=i/2
    if 19<=t<22.5 or 34.8<=t<35.5 or t>50: continue
    root=[130.813,110,87.307,97.999][i//4%4]
    note(music,t,root,.043,.66)
    if i%2==0: note(music,t+.015,88,.048,.22,-275)
    for j in range(2 if 7.5<=t<19 else 1):
        note(music,t+.22+j*.25,5500,.012,.09,kind='noise')
    if i%4 in (0,1,3):
        note(music,t+.08,root*[4,6,8,6][i%4],.021,.39)
    if 7.5<=t<19:
        note(music,t+.32,root*8,.023,.20)
        note(music,t+.24,1650,.038,.15,kind='noise')
for t in (2.45,5.06,7.32,22.75,23.58,23.97,25.4,27.12,28.33,29.24,31.43,32.17,36.04,37.25,39.44,42.28):
    note(fx,t,820,.085,.085,-4700)
    note(fx,t,2000,.04,.05,kind='noise')
for at,n,span in ((24.1,3,.58),(29.58,19,1.55),(37.4,3,.58),(39.78,19,2.25)):
    for i in range(n):
        note(fx,at+(i+1)*span/n,620+rng.integers(210),.028,.04,kind='tone')
for t in [7.47,11.86,15.46,19.05,35.35,43.16]:
    note(fx,t-.05,480,.14,.49,kind='noise')
for t in [21,31.5,42.4,49]:
    note(fx,t,659,.094,.36)
    note(fx,t+.123,988,.077,.63)
def stamp(t):
    ms=round(t*1000)
    return '00:00:%02d,%03d'%(ms//1000,ms%1000)
srt=''
for i,(a,b,line,_) in enumerate(timing):
    srt+=f'{i+1}\n{stamp(a)} --> {stamp(b)}\n{line}\n\n'
    music[round(a*sr):round(b*sr)]*=.78
Path('Direct.en.srt').write_text(srt)
mix=voice+music+fx
print('voice intervals',len(timing),'mix peak',abs(mix).max(),'audio length',len(mix)/sr)
sf.write('mix.wav',.9*mix/abs(mix).max(),sr,subtype='PCM_24')
