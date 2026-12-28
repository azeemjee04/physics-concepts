import numpy as np
from numba import njit,prange
@njit
def hsh(i,j,s):
    n=(i*374761393+j*668265263+s*1274126177)&0xffffffff
    n=((n^(n>>13))*1274126177)&0xffffffff
    return ((n^(n>>16))&0xffffff)/16777215.0
@njit
def noised(x,y,s):
    i=int(np.floor(x));j=int(np.floor(y));f=x-i;g=y-j
    u=f*f*f*(f*(f*6-15)+10);v=g*g*g*(g*(g*6-15)+10);du=30*f*f*(f*(f-2)+1);dv=30*g*g*(g*(g-2)+1)
    a=hsh(i,j,s);b=hsh(i+1,j,s);c=hsh(i,j+1,s);d=hsh(i+1,j+1,s);k=a-b-c+d
    return a+(b-a)*u+(c-a)*v+k*u*v, du*((b-a)+k*v), dv*((c-a)+k*u)
@njit
def fbm(x,y,s,o):
    r=0.;a=.5
    for k in range(o):
        r+=a*noised(x,y,s+k)[0];x,y=1.6*x+1.2*y+7.1,-1.2*x+1.6*y+3.3;a*=.5
    return r
@njit
def erode(x,y,s,o,q=1.):
    r=0.;a=.5;dx=0.;dy=0.
    for k in range(o):
        n,u,v=noised(x,y,s+k);dx+=u;dy+=v
        r+=a*n/(1+q*(dx*dx+dy*dy));a*=.5;x,y=1.6*x-1.2*y,1.2*x+1.6*y
    return r
@njit
def ss(a,b,x):
    t=min(1.,max(0.,(x-a)/(b-a)));return t*t*(3-2*t)
@njit
def shore(x): return 430+110*(fbm(x/420+3.3,.5,11,3)-.45)-.00022*x*x*0+90*ss(100,420,-x)*-1+60*ss(150,500,x)*-1
PK=np.array([[620.,4300,1080,1150],[-1500.,5200,900,1250],[2500.,5000,820,1100],[-2900.,4600,700,1000],[-350.,6200,900,1300]])
@njit
def H(x,y):
    d=y-shore(x)
    if d<0:return max(-6.,.12*d)
    e=erode(x/1450+11.3,y/1450+4.2,5,14,.75)
    h=1.5*ss(-3,14,d)-.05+.5*(fbm(x/9,y/9,44,4)-.5)*ss(0,8,d)+ss(0,900,d)*70*fbm(x/500,y/500,40,8)*1.3
    m=0.
    for p in PK: m+=p[2]*np.exp(-(((x-p[0])/p[3])**2+((y-p[1])/p[3])**2)*1.1)
    h+=ss(250,3000,d)*(m*(.42+1.15*e)+330*e)
    hi=ss(150,600,h);rg=0.;a=1.;X=x/210;Y=y/210
    for k in range(7):
        rg+=a*(1-abs(2*noised(X,Y,130+k)[0]-1));X,Y=1.6*X-1.2*Y,1.2*X+1.6*Y;a*=.5
    h+=hi*70*(rg-1.)
    side=ss(.28,.85,abs(x)/y)*ss(100,1500,d)
    h+=side*330*(.3+1.1*e)
    return h
@njit(parallel=True)
def grid(R,U):
    n=len(R);m=len(U);P=np.empty((n,m,3),np.float32)
    for i in prange(n):
        for j in range(m):
            x=R[i]*U[j];P[i,j,0]=x;P[i,j,1]=R[i];P[i,j,2]=H(x,R[i])
    return P
