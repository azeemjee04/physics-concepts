import re,json,subprocess,numpy as np,soundfile as sf
subprocess.run("ffmpeg -y -loglevel error -i ../voice2/r24.wav -af highpass=f=75,afftdn=nr=10:nf=-45 clean.wav",shell=True,check=True)
x,sr=sf.read("clean.wav",dtype="float32");T=len(x)/sr
subprocess.run("ffmpeg -y -loglevel error -i ../fix/r24.wav -af highpass=f=75,afftdn=nr=10:nf=-45 new.wav",shell=True,check=True)
z,_=sf.read("new.wav",dtype="float32")
def lvl(y):
    h=sr//50;e=np.sqrt((y[:len(y)//h*h].reshape(-1,h)**2).mean(1));return np.sqrt((e[e>np.percentile(e,95)*.15]**2).mean())
A,B,n0,n1=63.9,66.2,0.2,8.75;z=z[int(n0*sr):int(n1*sr)];g=lvl(x[int(50*sr):int(90*sr)])/lvl(z);print("gain %.2f"%g)
z=z*g;f=int(.03*sr);z[:f]*=np.linspace(0,1,f);z[-f:]*=np.linspace(1,0,f)
x=np.concatenate([x[:int(A*sr)],z,x[int(B*sr):]]);T=len(x)/sr;DL=(n1-n0)-(B-A)
P=[(float(a),float(b)) for a,b in re.findall(r"\(([\d.]+), ([\d.]+)\)",open("../voice2/pauses.txt").read())]
P=[(p,q) for p,q in P if p<63]+[(63.5,.56)]+[(A+2.28-n0,.4),(A+5.74-n0,.38)]+[(A+8.5-n0,67.0-B+n1-8.5)]+[(p+DL,q) for p,q in P if p>67]
# shorten silences only: keep at most 0.55 s of any pause, never touch speech
keep=[];p0=0.45
for a,b in P[1:]:
    if b>.6: keep.append((p0,a+.3)); p0=a+b-.25
if T-p0>1.5: keep.append((p0,T))
C=[l.rstrip("\n").split("|") for l in open("caps.txt") if l.strip()]
LEAD=.6
def mp(t):
    o=LEAD
    for a,b in keep:
        if t<=a: return o
        if t<=b: return o+t-a
        o+=b-a
    return o
out=[np.zeros(int(LEAD*sr),np.float32)];n=int(.012*sr)
for a,b in keep:
    y=x[int(a*sr):int(b*sr)].copy();y[:n]*=np.linspace(0,1,n);y[-n:]*=np.linspace(1,0,n);out.append(y)
m=np.concatenate(out);end=len(m)/sr;F=int(np.ceil((end+7)*30));m=np.pad(m,(0,F*sr//30-len(m)));sf.write("voice.wav",m,sr)
K={};cap=[];st=[mp(float(c[1])) for c in C]+[end+.2]
for i,c in enumerate(C): K[c[0]]=round(st[i],2);cap.append(dict(s=round(st[i],2),e=round(st[i+1],2),c=c[2].replace("^","\u200f")))
K["end"]=round(end+.2,2)
h=sr//30;e=np.sqrt((m[:F*h].reshape(-1,h)**2).mean(1));e=np.clip(e/np.percentile(e[e>.01],90),0,1)
open("data.js","w").write("const D="+json.dumps(dict(C=cap,K=K,A=[round(float(v),2) for v in e],DUR=F/30,FPS=30)));open("frames","w").write(str(F))
print("orig %.1f edited %.1f total %.1f"%(T,end,F/30));print(K)
