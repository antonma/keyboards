"""blender -b <blend> --python shot.py -- <set> <shot> <mood> <out.png> [scale] [samples]"""
import bpy,sys,math
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; SET,SHOT,MOOD,OUT=a[:4]; SC=float(a[4]) if len(a)>4 else 1; SMP=int(a[5]) if len(a)>5 else 256
sc=bpy.context.scene; root=bpy.data.objects['Board']; bpy.context.view_layer.update()
D=bpy.data; night=MOOD=='night'
def setm(n,**k):
    b=D.materials[n].node_tree.nodes['Principled BSDF']
    for q,v in k.items(): b.inputs[q.replace('_',' ')].default_value=v
def key(n):
    for o in D.collections['Caps'].objects:
        if o.name==n: return o.matrix_world@Vector((0,0,11))
    raise KeyError(n)
def area(n,loc,tgt,sx,sy,e,c=(1,1,1)):
    l=D.lights.new(n,'AREA'); l.shape='RECTANGLE'; l.size=sx; l.size_y=sy; l.energy=e*1e6; l.color=c
    o=D.objects.new(n,l); D.collections['Studio'].objects.link(o); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
w=D.worlds.new('W'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']
if night:
    setm('Ground',Base_Color=(.016,.016,.017,1),Roughness=.5); bg.inputs[0].default_value=(.55,.6,.7,1); bg.inputs[1].default_value=.10
    area('Top',(-60,260,620),(0,0,0),700,300,2.6,(1,.97,.93)); area('Left',(-620,-160,330),(0,0,0),260,420,1.0,(.85,.92,1)); area('Rim',(320,620,240),(0,0,0),700,120,1.5,(1,.9,.8))
    D.lights['LED'].energy=9000
else:
    if SET=='alpine': setm('Ground',Base_Color=(.60,.585,.565,1),Roughness=.7)
    else: setm('Ground',Base_Color=(.66,.60,.53,1),Roughness=.7)
    bg.inputs[0].default_value=(.95,.97,1,1); bg.inputs[1].default_value=.30
    area('Key',(-560,330,640),(0,0,0),300,300,5.6,(1,.965,.92)); area('Fill',(620,-420,520),(0,0,0),600,500,.7,(.92,.96,1)); area('Top',(0,120,900),(0,0,0),900,300,1.0)
    D.lights['LED'].energy=0
    D.collections['LEDs'].hide_render=True
cd=D.cameras.new('Cam'); cam=D.objects.new('Cam',cd); D.collections['Studio'].objects.link(cam); sc.camera=cam; cd.clip_end=9000; cd.clip_start=5
def look(loc,t,lens,f=None,focus=None,roll=0):
    cam.location=loc; q=(Vector(t)-Vector(loc)).to_track_quat('-Z','Y'); cam.rotation_euler=q.to_euler(); cd.lens=lens
    if f: cd.dof.use_dof=True; cd.dof.aperture_fstop=f; cd.dof.focus_distance=(Vector(focus or t)-Vector(loc)).length
rx,ry=2400,1350
A=SET=='alpine'
if SHOT=='hero': look((-420,-830,560),(-14,-10,6),73,None)
elif SHOT=='macro':
    t=key('key_s_r3' if A else 'key_s'); look(t+Vector((-118,-190,125)),t+Vector((8,2,-3)),85,16,t)   # DOF-Skala: mm-Szene
elif SHOT=='enter':
    t=key('key_ISO_Enter_r4_r3' if A else 'key_enter_iso'); look(t+Vector((-95,-165,150)),t+Vector((-6,-8,-4)),75,16,t)
elif SHOT=='top': look((0,-70,1150),(0,-1,10),88); ry=1000
elif SHOT=='cap':
    t=key('key_y_r2' if A else 'key_y'); look(t+Vector((0,-130,42)),t+Vector((0,0,-3)),90,16,t)
if SHOT=='cmp':
    t=(key('key_w_r4')+key('key_s_r3'))/2; look(t+Vector((2,8,230)),t,125); cam.rotation_euler=root.rotation_euler; cam.location=t+root.matrix_world.to_3x3()@Vector((2,6,230)); rx,ry=1500,1160
elif SHOT=='side':
    R=root.matrix_world; xs=[o.location for o in D.collections['Caps'].objects]; mx=max(v.x for v in xs)-25
    for c_ in ('Caps','Smoke','Switches','LEDs'):   # letzte Spalte (2u-Tasten) ausblenden, 1u-Profil aller Reihen sichtbar
        for o in D.collections[c_].objects: o.hide_render=o.location.x>mx+15
    cam.location=R@Vector((mx+400,0,7)); cd.lens=105
    cam.rotation_euler=(R.to_3x3()@__import__('mathutils').Matrix(((0,0,1),(1,0,0),(0,1,0)))).to_euler(); rx,ry=2400,400
sc.render.resolution_x,sc.render.resolution_y=rx,ry; sc.render.resolution_percentage=int(100*SC); sc.render.filepath=OUT
p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
for d in p.devices: d.use=d.type=='OPTIX'
c=sc.cycles; c.device='GPU'; c.samples=SMP; c.use_adaptive_sampling=True; c.adaptive_threshold=.012; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=16; c.transmission_bounces=14; c.sample_clamp_indirect=6; c.caustics_refractive=False; c.caustics_reflective=False; c.use_light_tree=True
sc.view_settings.view_transform='Khronos PBR Neutral'; sc.view_settings.look='None'; sc.view_settings.exposure=0
if len(a)>6: bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=a[6]); sys.exit()   # Szene mit Licht+Kamera speichern statt rendern
sc.render.image_settings.file_format='PNG'; bpy.ops.render.render(write_still=True); print('DONE',OUT)
