import sys,subprocess;from water import *
env=load('full.exr');F=30
def go(n,k0,am,hw,t0):
    p=subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s 1920x1080 -r 30 -i - -c:v libx264 -crf 12 -preset fast -pix_fmt yuv420p {k0}.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(n*F)):
        t=i/F;u=t/n;w=hw[0]+(hw[1]-hw[0])*u;p.stdin.write(tm(frame(env,t0+t,am(t),w,.35*w/.56,spp=10)).tobytes())
        if i%60==0:print(k0,i,flush=True)
    p.stdin.close();p.wait()
sm=lambda x:x*x*(3-2*x)
go(9,'C',lambda t:.012+.988*sm(min(1,max(0,(t-.8)/3.6)))**1.5,(.548,.556),7.)
go(7,'A',lambda t:.012,(.577,.548),0.)
