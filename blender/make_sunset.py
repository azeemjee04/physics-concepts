import bpy,sys,math,random,time
from mathutils import noise,Vector
out,els,res,spp=sys.argv[1],[float(q) for q in sys.argv[2].split(',')],int(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.max_bounces=4
s.render.resolution_x=res;s.render.resolution_y=res*9//16
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear()
sky=nt.nodes.new('ShaderNodeTexSky');bg=nt.nodes.new('ShaderNodeBackground');o=nt.nodes.new('ShaderNodeOutputWorld');nt.links.new(sky.outputs[0],bg.inputs[0]);nt.links.new(bg.outputs[0],o.inputs[0])
print('SKY',[e.identifier for e in sky.bl_rna.properties['sky_type'].enum_items],[p.identifier for p in sky.bl_rna.properties if not p.is_readonly][-20:])
print('VT',[e.identifier for e in s.view_settings.bl_rna.properties['view_transform'].enum_items], s.view_settings.view_transform)
def mat(n,col,r=.9,m=0):
    q=bpy.data.materials.new(n);q.use_nodes=True;b=q.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m;return q
def hill(y,h,sc,seed,col,x=900,d=120):
    n=160;v=[];f=[]
    for j in range(12):
        for i in range(n+1):
            X=(i/n-.5)*2*x;t=j/11;z=h*(.45+.55*noise.fractal(Vector((X/sc,seed,0)),1,2,5))*math.sin(math.pi*min(1,t*1.0)/1)**.8
            v.append((X,y+t*d,z-1))
    for j in range(11):
        for i in range(n):a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('h');me.from_pydata(v,[],f);ob=bpy.data.objects.new('h',me);ob.data.materials.append(mat('h',col));s.collection.objects.link(ob)
    for p in me.polygons:p.use_smooth=True
hill(700,42,150,3.3,(.05,.09,.05));hill(480,20,90,8.1,(.04,.10,.03))
bpy.ops.mesh.primitive_plane_add(size=6000);wa=bpy.context.object;m=mat('water',(.02,.05,.07),.07);nt2=m.node_tree;nz=nt2.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=900;nz.inputs['Detail'].default_value=4;bp=nt2.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.25;bp.inputs['Distance'].default_value=.4;nt2.links.new(nz.outputs[0],bp.inputs['Height']);nt2.links.new(bp.outputs[0],nt2.nodes['Principled BSDF'].inputs['Normal']);wa.data.materials.append(m)
cam=bpy.data.cameras.new('c');cam.lens=24;cam.clip_end=9000;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co;co.location=(0,0,5);co.rotation_euler=(math.radians(102),0,0)
for t in ('MULTIPLE_SCATTERING','NISHITA'):
    try: sky.sky_type=t;break
    except Exception as e: print(e)
sky.sun_disc=False;sky.sun_rotation=0;sky.aerosol_density=.12;sky.air_density=1.5
s.view_settings.view_transform='Standard'
def tr(e):
    e=max(e,0);am=1/(math.sin(math.radians(e))+.50572*(e+6.07995)**-1.6364);return [math.exp(-k*am) for k in(.041,.097,.185)]
bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=48,ring_count=24);sd=bpy.context.object;sm=bpy.data.materials.new('sun');sm.use_nodes=True;sn=sm.node_tree;sn.nodes.clear();em=sn.nodes.new('ShaderNodeEmission');so=sn.nodes.new('ShaderNodeOutputMaterial');sn.links.new(em.outputs[0],so.inputs[0]);sd.data.materials.append(sm)
def setup(e):
    sky.sun_elevation=math.radians(max(e,-3));D=5000;a=math.radians(e);sd.location=(0,D*math.cos(a),5+D*math.sin(a));sd.scale=(120,)*3
    q=tr(e);m=max(q);import numpy as np;ex=float(np.interp(e,[-1,0,1,3,8,15,28],[-3.1,-3.3,-3.7,-4.2,-4.5,-4.45,-4.2]));k=0;s.view_settings.exposure=ex
    L=1.25/2**ex;em.inputs['Color'].default_value=(q[0]/m,(q[1]/m)**(1.5+.9*max(0,1-max(e,0)/6)),(q[2]/m)**1.3,1);em.inputs['Strength'].default_value=L
N=60;els=[28-(28.6)*(i/(N-1))**.75 if 0 else 28+(-.6-28)*(1-(1-i/(N-1))**1.35) for i in range(N)]
s.render.threads_mode='FIXED';s.render.threads=2
s.frame_start=1;s.frame_end=N
for i,e in enumerate(els):
    setup(e)
    for ow,p in((sky,'sun_elevation'),(sd,'location'),(s.view_settings,'exposure'),(em.inputs['Color'],'default_value'),(em.inputs['Strength'],'default_value')):ow.keyframe_insert(p,frame=i+1)
bpy.ops.wm.save_as_mainfile(filepath=out+'/Sunset_Scattering.blend')
if 'test' in sys.argv: els=[els[0],els[60],els[100],els[112]]
for i,e in enumerate(els):
    t=time.time();s.frame_set(i+1 if 'test' not in sys.argv else [1,61,101,113][i]);s.render.filepath=f'{out}/{i:03d}.png';bpy.ops.render.render(write_still=True);print('T',e,round(time.time()-t,1))
