import numpy as np,OpenEXR,sys,math
from numba import njit,prange
from PIL import Image
def load(exr):
    E=np.load('env.npy');z=np.array(OpenEXR.File(exr).parts[1].channels['ViewLayer.Depth.Z'].pixels,np.float32);z=z.reshape(z.shape[:2]);H=z.shape[0]
    ys=.99-(np.arange(H)+.5)/H*1.05
    land=((2.2+ys[:,None]*z)>0.02)|(ys[:,None]>0);return E,np.minimum(z,1e5).astype(np.float32),land.astype(np.float32)
class Sea:
    def __init__(s,L,rms,kp,seed,N=512,wind=(.5,.86)):
        r=np.random.default_rng(seed);k=np.fft.fftfreq(N,L/N)*2*np.pi;kx,ky=np.meshgrid(k,k);K=np.hypot(kx,ky);K[0,0]=1
        D=.35+.65*((kx*wind[0]+ky*wind[1])/K)**2
        P=np.exp(-(kp/K)**2)*K**-4.*D*np.exp(-(K/(kp*14))**2);P[0,0]=0
        s.a=(r.normal(size=K.shape)+1j*r.normal(size=K.shape))*np.sqrt(P);s.kx,s.ky=kx,ky;s.w=np.sqrt(9.81*K+7.3e-5*K**3);s.L=L
        s.g=1.;sx,sy=s.raw(0);s.g=rms/np.sqrt((sx**2+sy**2).mean()/2)
    def raw(s,t):
        A=s.a*np.exp(-1j*s.w*t);B=np.fft.ifft2(A*(1j*s.kx-s.ky)*s.g);# real of ifft gives sx, imag trick needs symmetry
        return np.fft.ifft2(1j*s.kx*A).real*s.g,np.fft.ifft2(1j*s.ky*A).real*s.g
    def mips(s,t):
        x,y=s.raw(t);M=[];v0=(x**2+y**2).mean()/2;V=[]
        for l in range(8):
            M.append(np.stack([x,y],-1).astype(np.float32));V.append(max(0.,v0-(x**2+y**2).mean()/2))
            x=(x[::2,::2]+x[1::2,::2]+x[::2,1::2]+x[1::2,1::2])/4;y=(y[::2,::2]+y[1::2,::2]+y[::2,1::2]+y[1::2,1::2])/4
        n=np.array([len(m) for m in M]);off=np.r_[0,np.cumsum(n*n)][:-1];return np.concatenate([m.reshape(-1,2) for m in M]),n,off,np.array(V)
@njit(inline='always')
def bil(E,x,y):
    H,W=E.shape[:2];x=min(max(x,0.),W-1.001);y=min(max(y,0.),H-1.001);i=int(y);j=int(x);f=y-i;g=x-j
    return (E[i,j]*(1-g)+E[i,j+1]*g)*(1-f)+(E[i+1,j]*(1-g)+E[i+1,j+1]*g)*f
@njit(inline='always')
def bil3(E,x,y):
    H,W=E.shape[:2];x=min(max(x,0.),W-1.001);y=min(max(y,0.),H-1.001);i=int(y);j=int(x);f=y-i;g=x-j;a=(1-g)*(1-f);b=g*(1-f);c=(1-g)*f;d=g*f
    return a*E[i,j,0]+b*E[i,j+1,0]+c*E[i+1,j,0]+d*E[i+1,j+1,0],a*E[i,j,1]+b*E[i,j+1,1]+c*E[i+1,j,1]+d*E[i+1,j+1,1],a*E[i,j,2]+b*E[i,j+1,2]+c*E[i+1,j,2]+d*E[i+1,j+1,2]
@njit(inline='always')
def slope(M,n,off,V,L,x,y,fp):
    l=min(7,max(0,int(math.log2(max(1.,fp/(L/n[0])))+.5)));N=n[l];u=(x/L%1.)*N;v=(y/L%1.)*N;i=int(v)%N;j=int(u)%N;f=v-int(v);g=u-int(u);a=(i+1)%N;b=(j+1)%N;o=off[l]
    p=o+i*N;q=o+a*N;w0=(1-g)*(1-f);w1=g*(1-f);w2=(1-g)*f;w3=g*f
    return M[p+j,0]*w0+M[p+b,0]*w1+M[q+j,0]*w2+M[q+b,0]*w3,M[p+j,1]*w0+M[p+b,1]*w1+M[q+j,1]*w2+M[q+b,1]*w3,V[l]
@njit(parallel=True,fastmath=True)
def draw(E,Z,LM,W,H,x0,x1,z1,spp,hc,A,An,Ao,AV,AL,B,Bn,Bo,BV,BL,amp,dof,cut):
    out=np.empty((H,W,3),np.float32);eh,ew=Z.shape;px=(x1-x0)/W;kx=ew/1.8;ky=eh/1.05
    for i in prange(H):
        np.random.seed(i)
        for j in range(W):
            r=0.;g=0.;b=0.
            for s in range(spp):
                x=x0+(j+(s+np.random.random())/spp)*px;z=z1-(i+((s*7)%spp+np.random.random())/spp)*px
                if dof>0 :
                    q=6.283*np.random.random();w=math.sqrt(np.random.random());t0=hc/max(-z,1e-4) if z<0 else 1e5
                    c=dof*max(0.,1-cut/t0);x+=c*w*math.cos(q);z+=c*w*math.sin(q)
                ex=(x+.9)*kx-.5;ez=(.99-z)*ky-.5
                if z>0 or bil(LM,ex,ez)>np.random.random():
                    p=bil3(E,ex,ez);r+=p[0];g+=p[1];b+=p[2];continue
                t=hc/max(-z,2e-4);X=x*t;Y=t;fp=t*px*1.5
                a=slope(A,An,Ao,AV,AL,X,Y,fp);c=slope(B,Bn,Bo,BV,BL,.8*X+.6*Y,-.6*X+.8*Y,fp);sd=math.sqrt(a[2]+c[2])
                gust=1.
                sx=(a[0]+.8*c[0]-.6*c[1]+sd*np.random.standard_normal())*amp*gust;sy=(a[1]+.6*c[0]+.8*c[1]+sd*np.random.standard_normal())*amp*gust
                il=1/math.sqrt(1+x*x+z*z);dx=x*il;dy=il;dz=z*il;nl=1/math.sqrt(1+sx*sx+sy*sy);nx=-sx*nl;ny=-sy*nl;nz=nl
                cs=-(dx*nx+dy*ny+dz*nz)
                if cs<.01: cs=.01
                rx=dx+2*cs*nx;ry=dy+2*cs*ny;rz=dz+2*cs*nz
                if rz<.01: rz=min(.4,.02-rz)
                if ry<.05: ry=.05
                F=.02+.98*(1-cs)**5
                u=rx/ry;v=rz/ry
                for k in range(3):
                    D=min(max(bil(Z,(u+.9)*kx,(.99-v)*ky),t+1),1e5);q=(D-t)/ry;u=(X+rx*q)/D;v=max((rz*q-hc)/D,-.02)
                    if v<0 and D>2e4: v=0.
                # colour from the landscape picture; below its shore keep the shore
                yy=(.99-v)*ky-.5
                p=bil3(E,(min(max(u,-.89),.89)+.9)*kx-.5,yy)
                r+=F*p[0]+(1-F)*.018;g+=F*p[1]+(1-F)*.050;b+=F*p[2]+(1-F)*.062
            out[i,j,0]=r/spp;out[i,j,1]=g/spp;out[i,j,2]=b/spp
    return out
def tm(x,e=1.0):
    x=np.maximum(x*e,0);x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return (np.clip(x,0,1)**(1/2.2)*255+.5).astype(np.uint8)
S1=Sea(41.,.055,1.1,1);S2=Sea(7.3,.05,6.,2)
def frame(env,t,amp,hw,top,W=1920,H=1080,spp=12,hc=2.2,dof=0.,cut=1.):
    a=S1.mips(t);b=S2.mips(t);return draw(*env,W,H,-hw,hw,top,spp,hc,*a[:3],a[3],S1.L,*b[:3],b[3],S2.L,amp,dof,cut)
