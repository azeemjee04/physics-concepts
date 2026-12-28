# side view: a real cut through the water, camera just above the surface
import sys,json;from water import *
def prof(x,a): return a*(.032*np.sin(x*9.2+.4)+.009*np.sin(x*21.5+1.9))
def side(env,a):
    W,H=1920,1080;hw=.577;cut=2.2;hc=.52;top=.215
    im=frame(env,3,.02 if a==0 else .75,hw,top,W,H,48,hc,dof=.0022,cut=cut)*.52
    x=(np.arange(W)+.5)/W*2*hw-hw;s=(top-(-hc/cut+prof(x*cut,a)/cut))/(2*hw)*W
    y=np.arange(H)[:,None]+.5;d=np.clip((y-s)/(H-s.mean()),0,1)[...,None];c=np.clip(y-s+.5,0,1)[...,None]
    w=np.array([.030,.17,.235])*(1-d)**1.6+np.array([.004,.022,.045]);w=w+np.array([.30,.45,.5])*np.exp(-np.abs(y-s-1.5)/2.2)[...,None]
    im=im*(1-c)+w*c;return tm(im)
if __name__=='__main__':
    env=load(sys.argv[1])
    for a in(0,1): Image.fromarray(side(env,a)).save(f'side{a}.png')
    Image.fromarray(tm(frame(env,3,.012,.56,.35,spp=16))).save('A.png');Image.fromarray(tm(frame(env,6,1.,.56,.35,spp=16))).save('C.png')
