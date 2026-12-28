import numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H=1280,720;lam=46.;k=2*np.pi/lam;y0=560
X,Y=np.meshgrid(np.arange(W)+.5,np.arange(H)+.5)
def field(src,ph,amp):
    f=np.zeros((H,W),complex)
    for (x,y),p,a in zip(src,ph,amp):
        r=np.hypot(X-x,Y-y)+6;f+=a*np.exp(1j*(k*r+p))/np.sqrt(r)
    return f
def pic(f,gain,surface):
    v=np.clip(f.real*gain,-1,1);b=np.array([11,30,74.]);c=np.array([88,226,140.]);t=np.clip(v,0,1)[...,None]**1.2
    im=b*(1+.12*np.clip(-v,0,1)[...,None]*-2)+(c-b)*t
    if surface: im[y0+8:]=np.array([36,120,150.])*(1-.6*(Y[y0+8:]-y0)/(H-y0))[...,None]
    return Image.fromarray(np.clip(im,0,255).astype(np.uint8))
th=np.radians(42);rng=np.random.default_rng(3)
one=field([(640,360)],[0],[1]);pic(one,9,0).save('one.png')
xs=[560,640,720];pic(field([(x,y0) for x in xs],[k*x*np.sin(th) for x in xs],[1]*3),4.5,1).save('few.png')
xs=np.arange(330,950,lam/8);a=np.exp(-((xs-640)/190)**4);f=field([(x,y0) for x in xs],[k*x*np.sin(th) for x in xs],a);pic(f,.95/np.percentile(abs(f[:y0-60]),97),1).save('many.png')
s=np.c_[rng.uniform(330,950,11),rng.uniform(180,560,11)];np.savetxt('air.txt',s);f=field(s,k*(s[:,0]*np.sin(th)+s[:,1]*np.cos(th)),np.ones(11));pic(f,3.6,0).save('air.png')
