import bpy,numpy as np,sys,math,time
sys.path.insert(0,'.');from terrain import *
Q=float(sys.argv[1]);SPP=int(sys.argv[2]);out=sys.argv[3]
rng=np.random.default_rng(4)
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mesh(name,V,F,col=None):
    V=np.asarray(V,np.float32).reshape(-1,3);F=np.asarray(F,np.int32);k=F.shape[1]
    me=bpy.data.meshes.new(name);me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.ravel())
    me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32));me.update(calc_edges=True)
    if col is not None:
        a=me.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.c_[col,np.ones(len(col))].astype(np.float32).ravel())
    o=bpy.data.objects.new(name,me);S.collection.objects.link(o);return o
def mat(name,rough=.9,trans=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.2
    a=n.nodes.new('ShaderNodeVertexColor');a.layer_name='c';n.links.new(a.outputs[0],b.inputs['Base Color']);return m
R=np.geomspace(330,8500,int(1500*max(Q,.45)));U=np.linspace(-1.15,1.15,int(2500*max(Q,.45)))
P=grid(R,U);n,m=P.shape[:2]
T0=np.gradient(P,axis=0);T1=np.gradient(P,axis=1);N=np.cross(T1,T0);N/=np.linalg.norm(N,axis=2,keepdims=True);sl=N[...,2]
@njit(parallel=True)
def fb(P,s,o,seed):
    r=np.empty(P.shape[:2])
    for i in prange(P.shape[0]):
        for j in range(P.shape[1]): r[i,j]=fbm(P[i,j,0]/s,P[i,j,1]/s,seed,o)
    return r
f1=fb(P,60,6,70);f2=fb(P,400,6,80);f3=fb(P,9,4,90)
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
z=P[...,2]
C=lambda r,g,b:np.array([r,g,b])
rock=C(.17,.16,.155)*(.55+.9*f1[...,None])*(.7+.6*f3[...,None])
strat=.85+.3*np.sin(z/14+f2*14)[...,None]*.5;rock=rock*strat
grass=C(.075,.105,.03)*(.6+.8*f3[...,None])+C(.05,.035,.0)*f2[...,None]
scrub=C(.055,.075,.028)*(.6+.8*f1[...,None])
c=rock+(scrub-rock)*(sm(.62,.80,sl+.12*(f1-.5))*(1-sm(480,760,z+260*(f2-.5))))[...,None]
c=c+(grass-c)*(sm(.75,.9,sl)*(1-sm(110,320,z+120*(f2-.5))))[...,None]
snow=sm(.60,.74,sl+.22*(f1-.5)+.12*(f3-.5))*sm(560,800,z+330*(f2-.5)+160*(f1-.5))
c=c+(C(.86,.88,.92)-c)*snow[...,None]
beach=(1-sm(.25,.8,z+.5*(f3-.5)))
c=c+(C(.19,.17,.14)*(.5+f3[...,None])-c)*beach[...,None]
idx=np.arange(n*m).reshape(n,m);F=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4)
g=mesh('land',P,F,c.reshape(-1,3));g.data.materials.append(mat('land'));g.data.shade_smooth()
# conifers
def conifer(seed):
    r=np.random.default_rng(seed);V=[];Fc=[];Cc=[]
    def tri(a,b,d,c0):
        i=len(V);V.extend([a,b,d]);Fc.append((i,i+1,i+2));Cc.extend([c0]*3)
    for k in range(6):
        a=k*math.tau/6;b=a+math.tau/6;tri((.012*math.cos(a),.012*math.sin(a),0),(.012*math.cos(b),.012*math.sin(b),0),(0,0,.95),(.05,.035,.025))
    w=26
    for i in range(w):
        t=i/(w-1);h=.07+.9*t;L=(.19*(1-t)**.8+.012)*r.uniform(.85,1.1);nb=int(11-5*t)
        for b in range(nb):
            a=r.uniform(0,math.tau);l=L*r.uniform(.6,1.15);dr=l*r.uniform(.25,.55);d=np.array([math.cos(a),math.sin(a),0]);p=np.array([-d[1],d[0],0]);z0=np.array([0,0,h+r.uniform(-.015,.015)])
            nn=6
            for q in range(nn):
                s=(q+.6)/nn;base=z0+d*l*s*.92-np.array([0,0,dr*s*s]);wd=l*.42*(1-s*.65)
                for sg in(-1,1):
                    g0=r.uniform(.6,1.25);col=np.array([.022,.045,.018])*g0*(.6+.7*s)
                    e=base+p*sg*wd*r.uniform(.7,1.1)+d*l*.16-np.array([0,0,dr*.25+wd*.25]);tri(base-d*l*.09,base+d*l*.11,e,col)
    o=mesh('tree%d'%seed,V,Fc,np.array(Cc));return o
tm=mat('tree',.8);trees=[conifer(s) for s in range(4)]
@njit
def HV(x,y): 
    r=np.empty(len(x))
    for i in range(len(x)): r[i]=H(x[i],y[i])
    return r
@njit
def FV(x,y,s,seed):
    r=np.empty(len(x))
    for i in range(len(x)): r[i]=fbm(x[i]/s,y[i]/s,seed,5)
    return r
K=int(260000);yy=np.exp(rng.uniform(np.log(340),np.log(3600),K));xx=yy*rng.uniform(-1.05,1.05,K);h=HV(xx,yy);sx=(HV(xx+4,yy)-HV(xx-4,yy))/8;sy=(HV(xx,yy+4)-HV(xx,yy-4))/8;slp=np.hypot(sx,sy)
den=sm(.36,.56,FV(xx,yy,170,200))*.9+.1*sm(.5,.6,FV(xx,yy,30,210));den*=(1-sm(.75,1.05,slp))*(1-sm(300,430,h+150*(FV(xx,yy,300,220)-.5)))*sm(1.05,1.5,h)
keep=rng.random(K)<den*np.clip((yy/700)**1.2,.32,1)*np.where(HV(xx,yy-14)<.4,.5,1)
xx,yy,h=xx[keep],yy[keep],h[keep];print('trees',len(xx))
size=rng.uniform(9,21,len(xx))*(.75+.5*FV(xx,yy,60,230));ang=rng.uniform(0,math.tau,len(xx));kind=rng.integers(0,4,len(xx))
for k,o in enumerate(trees):
    o.data.materials.append(tm);s=kind==k;q=size[s]*.5;a=ang[s];c0=np.stack([xx[s],yy[s],h[s]-.2],-1)
    V=np.stack([c0+np.stack([np.cos(a+j*math.pi/2)*q*math.sqrt(2),np.sin(a+j*math.pi/2)*q*math.sqrt(2),0*q],-1) for j in range(4)],1)
    e=mesh('em%d'%k,V,np.arange(4*len(q)).reshape(-1,4));e.instance_type='FACES';e.use_instance_faces_scale=True;e.show_instancer_for_render=False;o.parent=e
# light
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;nt=w.node_tree;sk=nt.nodes.new('ShaderNodeTexSky');el=math.radians(24);az=math.radians(-112)
sk.sky_type='MULTIPLE_SCATTERING';sk.sun_disc=False;sk.sun_elevation=el;sk.sun_rotation=az;nt.links.new(sk.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=.085
sn=bpy.data.lights.new('s','SUN');sn.energy=5.4;sn.color=(1,.87,.72);sn.angle=.009;so=bpy.data.objects.new('s',sn);S.collection.objects.link(so)
from mathutils import Vector
sd=Vector((math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)));so.rotation_euler=sd.to_track_quat('Z','Y').to_euler()
# camera: linear picture, x/y from -0.9..0.9, z/y from -0.06..0.99
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co;co.location=(0,0,2.2);co.rotation_euler=(math.pi/2,0,0)
W=int(3780*Q)//2*2;Hh=int(W*1.05/1.8)//2*2;cam.sensor_width=36;cam.lens=36/1.8;cam.shift_y=.465/1.8;cam.clip_end=30000;cam.clip_start=.5
S.render.engine='CYCLES';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03
S.render.resolution_x=W;S.render.resolution_y=Hh;S.render.resolution_percentage=100;S.render.threads_mode='AUTO';S.cycles.device='CPU'
S.view_layers[0].use_pass_z=True;S.render.film_transparent=False
S.render.image_settings.media_type='MULTI_LAYER_IMAGE' if hasattr(S.render.image_settings,'media_type') else None
S.render.image_settings.file_format='OPEN_EXR_MULTILAYER';S.render.image_settings.color_depth='32';S.render.filepath=out
t=time.time();bpy.ops.render.render(write_still=True);print('render',time.time()-t)
