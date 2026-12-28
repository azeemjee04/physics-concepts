import OpenEXR,numpy as np,sys
from numba import njit,prange
from terrain import fbm,ss
from PIL import Image
f=OpenEXR.File(sys.argv[1]);P=f.parts
rgb=np.array(P[0].channels['ViewLayer.Combined'].pixels,np.float32)[...,:3]
z=np.array(P[1].channels['ViewLayer.Depth.Z'].pixels,np.float32);z=z.reshape(z.shape[:2])
H,W=z.shape;xs=(np.arange(W)+.5)/W*1.8-.9;ys=.99-(np.arange(H)+.5)/H*1.05
sky=z>2e4
@njit(parallel=True)
def clouds(xs,ys):
    r=np.zeros((len(ys),len(xs)),np.float32)
    for i in prange(len(ys)):
        y=ys[i]
        if y<=.01: continue
        for j in range(len(xs)):
            u=xs[j]/(y+.16);v=1/(y+.16)
            w=fbm(u*1.1+3,v*1.1,300,4)
            n=fbm(u*1.5+w*1.3+9.2,v*3.4+w*1.6+2.1,310,11)
            r[i,j]=ss(.52,.80,n)*ss(.02,.16,y)
    return r
c=clouds(xs,ys)[...,None]*.62
rgb=np.where(sky[...,None],rgb*(1-c)+c*np.array([1.02,.97,.95],np.float32)*.92,rgb)
hz=rgb[np.argmin(abs(ys-.10)),:][sky[np.argmin(abs(ys-.10))]] if sky[np.argmin(abs(ys-.10))].any() else np.array([[.6,.7,.8]])
hz=np.median(hz,0)*np.array([.80,.93,1.06]);print('haze',hz)
t=1-np.exp(-np.maximum(z-250,0)[...,None]/np.array([26000,20000,14000],np.float32));rgb=np.where(sky[...,None],rgb,rgb*(1-t)+hz*t)
np.save('env.npy',rgb.astype(np.float32))
def tm(x,e=1.0):
    x=np.maximum(x*e,0);x=(x*(2.51*x+.03))/(x*(2.43*x+.59)+.14);return np.clip(x,0,1)**(1/2.2)
Image.fromarray((tm(rgb)*255).astype(np.uint8)).save('env.jpg',quality=92)
