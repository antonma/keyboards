"""Produktvideo: vier Einstellungen als Frames rendern und mit Ueberblendungen schneiden.
Frames:  blender -b <set>_studio.blend --python video.py -- frames <ordner> [schritt] [skalierung] [samples] [einstellungen, z.B. ABCD] [16x9|9x16]
Schnitt: blender -b --factory-startup --python video.py -- edit <ordner> <out.mp4>
Vorhandene Frames werden uebersprungen (abgebrochene Laeufe fortsetzbar). Licht und Stimmung kommen aus der .blend (Alpine: Nacht, Hello: Tag)."""
import bpy,sys,math,os
from mathutils import Vector,Quaternion
a=sys.argv[sys.argv.index('--')+1:]; MODE,DIR=a[:2]
SHOTS=dict(A=96,B=100,C=92,D=85); XF=16; FPS=24      # 373 Frames - 3 x 16 Ueberblendung = 325 = 13.5 s
sc=bpy.context.scene
if MODE=='frames':
    STEP=int(a[2]) if len(a)>2 else 1; SC=float(a[3]) if len(a)>3 else 1; SMP=int(a[4]) if len(a)>4 else 96; WHICH=a[5] if len(a)>5 else 'ABCD'; TALL=len(a)>6 and a[6]=='9x16'
    root=bpy.data.objects['Board']; bpy.context.view_layer.update(); M=root.matrix_world.copy(); cam=sc.camera; cd=cam.data; led=bpy.data.lights['LED']; FULL=led.energy   # Nacht-Szene: LEDs gehen im Hero auf; Tag-Szene: 0, LEDs bleiben aus
    A_,H_,ENT=('key_a_r3','key_h_r3','key_ISO_Enter_r4_r3') if 'key_a_r3' in bpy.data.objects else ('key_a','key_h','key_enter_iso')
    key=lambda n:M@(bpy.data.objects[n].location+Vector((0,0,10.5)))
    ease=lambda t:t*t*(3-2*t); soft=lambda t:.75*t+.25*ease(t); mix=lambda p,q,t:p+(q-p)*t
    def look(loc,tgt,lens,f=None,focus=None):
        cam.location=loc; cam.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); cd.lens=lens; cd.dof.use_dof=bool(f)
        if f: cd.dof.aperture_fstop=f; cd.dof.focus_distance=(Vector(focus or tgt)-Vector(loc)).length
    def pose(s,i,n):
        t=i/(n-1); led.energy=FULL
        if s=='A':      # Hero: langsam naeher, Beleuchtung geht auf
            led.energy=FULL*ease(min(1,max(0,(i-16)/36))); u=soft(t); az=math.radians(mix(-30,-24,u)); d=mix(1200,1060,u)
            tg=Vector((-10,-10,6)); look(tg+Vector((math.sin(az)*d*.86,-math.cos(az)*d*.86,d*.50)),tg,73)
        elif s=='B':    # Makrofahrt entlang der Buchstabenreihen
            u=soft(t); tg=mix(key(A_),key(H_),u)+Vector((6,0,-3)); look(tg+Vector((-100,-165,mix(118,104,u))),tg,82,16)
        elif s=='C':    # Schwenk um den ISO-Enter
            u=soft(t); tg=key(ENT)+Vector((-7,-6,-3)); az=math.radians(mix(-40,14,u)); look(tg+Vector((math.sin(az)*165,-math.cos(az)*165,145)),tg,72,16)
        else:           # Draufsicht, zurueckziehen bis das ganze Board steht
            u=ease(min(1,t*1.12)); z=mix(690,1060,u); cam.location=M@Vector((mix(-60,0,u),0,z)); cam.rotation_euler=M.to_euler(); cd.lens=70; cd.dof.use_dof=False
    def pose_tall(s,i,n):     # Hochformat: Board laeuft in die Tiefe, am Ende dreht die Draufsicht das Board laengs ins Bild
        t=i/(n-1); led.energy=FULL
        if s=='A':
            led.energy=FULL*ease(min(1,max(0,(i-16)/36))); u=soft(t); az=math.radians(mix(-70,-65,u)); d=mix(1100,1025,u)
            tg=Vector((-22,8,0)); look(tg+Vector((math.sin(az)*d*.80,-math.cos(az)*d*.80,d*.60)),tg,62)
        elif s=='B':
            u=soft(t); tg=mix(key(A_),key(H_),u)+Vector((6,4,-3)); look(tg+Vector((-80,-165,mix(150,135,u))),tg,66,16)
        elif s=='C':
            u=soft(t); tg=key(ENT)+Vector((-6,-6,-3)); az=math.radians(mix(-40,14,u)); look(tg+Vector((math.sin(az)*165,-math.cos(az)*165,165)),tg,62,16)
        else:
            u=ease(min(1,t*1.12)); cam.location=M@Vector((mix(-110,0,u),mix(-12,0,u),mix(430,1060,u))); cam.rotation_euler=(M.to_3x3()@__import__('mathutils').Matrix.Rotation(math.radians(90*u),3,'Z')).to_euler(); cd.lens=70; cd.dof.use_dof=False
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='OPTIX'; p.get_devices()
    for d in p.devices: d.use=d.type=='OPTIX'
    c=sc.cycles; c.device='GPU'; c.samples=SMP; c.adaptive_threshold=.02; c.use_denoising=True; c.denoiser='OPTIX' if SC<1 else 'OPENIMAGEDENOISE'
    if hasattr(c,'denoising_use_gpu'): c.denoising_use_gpu=True
    sc.render.use_persistent_data=True; sc.render.resolution_x,sc.render.resolution_y=(1080,1920) if TALL else (1920,1080); sc.render.resolution_percentage=int(SC*100); sc.render.image_settings.file_format='PNG'
    os.makedirs(DIR,exist_ok=True)
    for s in WHICH:
        n=SHOTS[s]
        for i in range(0,n,STEP):
            f=f'{DIR}/{s}_{i+1:04d}.png'
            if os.path.exists(f): continue
            (pose_tall if TALL else pose)(s,i,n); c.seed=i; sc.render.filepath=f+'.part.png'; bpy.ops.render.render(write_still=True); os.replace(f+'.part.png',f)
        print('SHOT',s,'fertig',flush=True)
else:
    OUT=a[2]; ed=sc.sequence_editor_create(); st=ed.strips if hasattr(ed,'strips') else ed.sequences; start=1; prev=None
    for k,(s,n) in enumerate(SHOTS.items()):
        q=st.new_image(s,f'{DIR}/{s}_0001.png',1+k%2,start)
        for i in range(1,n): q.elements.append(f'{s}_{i+1:04d}.png')
        q.frame_final_duration=n
        if prev:
            kw=dict(name='X'+s,type='CROSS',channel=3+k,frame_start=start); st1=dict(input1=prev,input2=q)
            try: st.new_effect(**kw,length=XF,**st1)
            except TypeError: st.new_effect(**kw,frame_end=start+XF,seq1=prev,seq2=q)
        prev=q; start+=n-XF
    end=start+XF-1; sc.frame_start,sc.frame_end=1,end
    r=sc.render; r.use_sequencer=True; r.fps=FPS; r.resolution_x,r.resolution_y=bpy.data.images.load(f'{DIR}/A_0001.png').size; r.resolution_percentage=100; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'
    im=r.image_settings
    if hasattr(im,'media_type'): im.media_type='VIDEO'
    im.file_format='FFMPEG'; ff=r.ffmpeg; ff.format='MPEG4'; ff.codec='H264'; ff.constant_rate_factor='HIGH'; ff.ffmpeg_preset='GOOD'; ff.gopsize=24
    r.filepath=OUT; bpy.ops.render.render(animation=True); print('VIDEO',end,'Frames',OUT)
