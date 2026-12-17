"""Cloud-only media preparation. See SOURCES.md for the original footage."""
import concurrent.futures, hashlib, subprocess, sys, json, os
from pathlib import Path
out=Path('prepared')
out.mkdir(exist_ok=True)
clips={
 'lava.webm':'https://upload.wikimedia.org/wikipedia/commons/d/d0/Video_of_V3cam_being_destroyed_by_lava_fountain.webm',
 'jelly.mp4':'https://oceanexplorer.noaa.gov/wp-content/uploads/2018/07/0424-jelly-1920x1080-2.mp4',
 'dumbo.mp4':'https://oceanexplorer.noaa.gov/wp-content/uploads/2021/07/dumbo-atlantis-1280x720-1.mp4'}
def run(*a):
    subprocess.run(a,check=True)
def fetch(f,url):
    run('curl','-fsSL','--retry','2','--max-time','160','-A','DirectDemo/1.0 (github.com/mmkontis/direct-android)',url,'-o',str(f))
    print(f,hashlib.sha256(Path(f).read_bytes()).hexdigest(),flush=True)
def sample(k):
    f=out/k
    fetch(f,clips[k])
    duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    print(f,duration,flush=True)
    run("ffmpeg","-v","error","-i",f,"-vf",f"fps=24/{duration},scale=256:144,tile=4x6","-frames:v","1","-q:v","2",out/(k+".jpg"))
def speak():
    import soundfile as sf
    import numpy as np
    from kokoro_onnx import Kokoro
    from scipy.signal import resample_poly
    root='https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
    model='kokoro-v1.0.onnx'
    voices='voices-v1.0.bin'
    for k in (model,voices): fetch(k,root+k)
    engine=Kokoro(model,voices)
    lines=json.loads(Path('lines.json').read_text())
    track=np.zeros(52*48000)
    report=[]
    for i,(start,line) in enumerate(lines):
        span=(lines[i+1][0] if i+1<len(lines) else 51.7)-start-.12
        for speed in [1.035,1.12,1.21,1.31]:
            a,sr=engine.create(line,voice="af_heart",speed=speed,lang="en-us")
            idx=np.where(abs(a)>.007)[0]
            a=a[max(0,idx[0]-400):idx[-1]+800]
            if len(a)/sr<=span: break
        a=resample_poly(a,48000,sr)
        if len(a)>span*48000: raise ValueError(line)
        a=a/np.max(abs(a))*.79
        begin=round(start*48000)
        track[begin:begin+len(a)]=a
        report.append([start,round(start+len(a)/48000,3),line,speed])
        print(report[-1],flush=True)
    sf.write(out/'voice.wav',track,48000,subtype='PCM_24')
    (out/'timing.json').write_text(json.dumps(report,indent=2))
if sys.argv[1]=='footage':
    with concurrent.futures.ThreadPoolExecutor(3) as pool: list(pool.map(sample,clips))
else: speak()
