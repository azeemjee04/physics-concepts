import bpy,sys,math,random,time
out,ks,res,spp=sys.argv[1],[float(q) for q in sys.argv[2].split(',')],int(sys.argv[3]),int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.render.engine='CYCLES';c=s.cycles;c.device='CPU';c.samples=spp;c.use_denoising=True;c.max_bounces=24;c.volume_bounces=24
s.render.resolution_x=res;s.render.resolution_y=res*9//16;s.view_settings.view_transform='Standard'
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;nt=w.node_tree;nt.nodes.clear()
sky=nt.nodes.new('ShaderNodeTexSky');bg=nt.nodes.new('ShaderNodeBackground');o=nt.nodes.new('ShaderNodeOutputWorld');nt.links.new(sky.outputs[0],bg.inputs[0]);nt.links.new(bg.outputs[0],o.inputs[0])
sky.sun_disc=False;sky.sun_elevation=math.radians(60);sky.sun_rotation=math.radians(200);sky.aerosol_density=.3;bg.inputs[1].default_value=.13
L=bpy.data.lights.new('l','SUN');L.energy=3.4;L.angle=.01;lo=bpy.data.objects.new('l',L);s.collection.objects.link(lo);lo.rotation_euler=(math.radians(25),math.radians(12),0)
random.seed(4);mb=bpy.data.metaballs.new('m');mb.resolution=.09;mb.render_resolution=.09;mo=bpy.data.objects.new('m',mb);s.collection.objects.link(mo)
P=[]
for i in range(70):
    x=max(-1.7,min(1.7,random.gauss(0,1.2)));r=max(.28,1.0-abs(x)*.17)*random.uniform(.55,1);z=random.uniform(0,1)**1.3*max(.2,1.7-abs(x)*.42);P.append((x,max(-1,min(1,random.gauss(0,.6))),z,r))
for x,y,z,r in P:
    e=mb.elements.new();e.co=(x,y,z);e.radius=r*1.25
bpy.context.view_layer.objects.active=mo;mo.select_set(True);bpy.context.view_layer.update();bpy.ops.object.convert(target='MESH');ob=bpy.context.object
t=bpy.data.textures.new('t','CLOUDS');t.noise_scale=.38;t.noise_depth=5
sb=ob.modifiers.new('s','SUBSURF');sb.levels=sb.render_levels=1
d=ob.modifiers.new('d','DISPLACE');d.texture=t;d.strength=.42;d.mid_level=.5
m=bpy.data.materials.new('c');m.use_nodes=True;n=m.node_tree;n.nodes.clear();v=n.nodes.new('ShaderNodeVolumeScatter');v.inputs['Color'].default_value=(1,1,1,1);v.inputs['Anisotropy'].default_value=.35;mo2=n.nodes.new('ShaderNodeOutputMaterial');n.links.new(v.outputs[0],mo2.inputs['Volume']);ob.data.materials.clear();ob.data.materials.append(m)
cam=bpy.data.cameras.new('c');cam.lens=30;co=bpy.data.objects.new('c',cam);s.collection.objects.link(co);s.camera=co;co.location=(0,-8,-7);co.rotation_euler=(math.radians(132),0,0)
s.render.threads_mode='FIXED';s.render.threads=2
def setk(k):v.inputs['Density'].default_value=2.4*(1+5*k);ob.scale=(1+.75*k,1+1.0*k,.8+1.1*k)
for f,k in((1,0),(200,1)):
    setk(k);v.inputs['Density'].keyframe_insert('default_value',frame=f);ob.keyframe_insert('scale',frame=f)
s.frame_end=200;s.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=out+'/Cloud_Thin_to_Thick.blend');v.id_data.animation_data_clear();ob.animation_data_clear()
if 'full' in sys.argv: ks=[i/20 for i in range(21)]
for k in ks:
    t0=time.time();v.inputs['Density'].default_value=2.4*(1+5*k);ob.scale=(1+.75*k,1+1.0*k,.8+1.1*k)
    s.render.filepath=f'{out}/{round(k*20):03d}.png';bpy.ops.render.render(write_still=True);print('T',k,round(time.time()-t0,1))
