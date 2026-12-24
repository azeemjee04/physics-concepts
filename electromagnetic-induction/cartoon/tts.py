import sys,json,numpy as np,soundfile as sf,sherpa_onnx as so
from concurrent.futures import ProcessPoolExecutor
from lines import L
M="../tts/kokoro-int8-en-v0_19/"
def go(k):
    m=so.OfflineTtsModelConfig(kokoro=so.OfflineTtsKokoroModelConfig(model=M+"model.int8.onnx",voices=M+"voices.bin",tokens=M+"tokens.txt",data_dir=M+"espeak-ng-data"),num_threads=1)
    t=so.OfflineTts(so.OfflineTtsConfig(model=m,max_num_sentences=1))
    for l in L[k::4]:
        a=t.generate(l[4] or l[3],sid=9,speed=float(sys.argv[1]))
        x=np.array(a.samples,dtype=np.float32); i=np.where(abs(x)>.01)[0]
        x=x[max(0,i[0]-800):i[-1]+2400]; sf.write(f"{l[0]}.wav",x,a.sample_rate)
if __name__=="__main__":
    with ProcessPoolExecutor(4) as p: list(p.map(go,range(4)))
    t=0;T={}
    tot=sum(sf.info(l[0]+".wav").duration for l in L); gaps=sum(l[2] for l in L); k=(117.4-tot)/gaps; print("speech",tot,"gap scale",k)
    for l in L:
        d=sf.info(l[0]+".wav").duration; t+=l[2]*k; T[l[0]]=dict(s=round(t,3),e=round(t+d,3),scene=l[1],cap=l[3]); t+=d
    json.dump(T,open("timing.json","w"),ensure_ascii=False,indent=0)
    for k,v in T.items(): print(k,v["s"],v["e"])

    sr=24000; mix=np.zeros(120*sr,np.float32)
    for i,v in T.items():
        x,_=sf.read(i+".wav",dtype="float32"); a=int(v["s"]*sr); mix[a:a+len(x)]+=x
    sf.write("mix.wav",mix,sr)
    h=sr//30; e=np.sqrt((mix[:len(mix)//h*h].reshape(-1,h)**2).mean(1)); e=np.clip(e/np.percentile(e[e>.01],90),0,1); e=np.convolve(e,[.2,.6,.2],"same")
    open("data.js","w").write("const D="+json.dumps(dict(T=T,A=[round(float(q),2) for q in e],FPS=30,DUR=120)))
