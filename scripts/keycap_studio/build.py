"""DELTASET Keycap-Studio v2: Board aus <set>_layout.json + <set>_legends.png.
blender -b --python build.py -- <alpine|hello> <arbeitsordner> <out.blend>"""
import bpy,bmesh,math,json,sys,random
from mathutils import Vector
SET,W,OUT=sys.argv[sys.argv.index('--')+1:][:3]
L=json.load(open(f'{W}/{SET}_layout.json')); U=19.05; STA=SET=='alpine'
random.seed(7)
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def coll(n):
    c=bpy.data.collections.new(n); sc.collection.children.link(c); return c
C={n:coll(n) for n in('Caps','Smoke','Switches','LEDs','Case','Studio')}

# ---------- Geometrie ----------
if STA:   # Einzug hinten/vorne/seitlich aus dem Hersteller-Rahmen; Deckelhoehe, Wandwoelbung, Eckradien aus Prototyp-Fotos IMG_8280..8282
    # v3 (2026-12-23): gemessen an IMG_8344 (oben, Pitch 19.05 = 540 px) und IMG_8343 (Seite, Pitch 605 px).
    # Fingerflaeche ~13.8 x 14.1 mm, Kante knapp (0.35), Mulde: Seitenkante haengt vorne-hinten 0.38 durch (sag), Mitte zusaetzlich 0.22 (dish), Deckel 2.7, Seiten minimal bauchig (bow).
    P=dict(base=18.0,b=1.7,f=2.2,s=2.1,rb=2.0,rt=2.9,dish=.22,sag=.38,lid=2.7,fil=.35,pow=1.75,bow=.2)
    ROWS={"r1":(10.5,-5.9),"r2":(10.6,-.4),"r3":(10.7,0.0),"r4":(10.0,-1.5),"r5":(12.1,.6),"r6":(11.9,0.0)}
else:     # MOA: Freigabe-Masse 2026-10-05
    P=dict(H=9.8,base=18.0,top=12.5,wz=6.6,ww=16.6,rb=2.4,rt=5.2,dish=.6)

def rrect(x0,x1,y0,y1,r,nx,ny,A=14):
    r=max(min(r,(x1-x0)/2-1e-3,(y1-y0)/2-1e-3),1e-3); out=[]
    cs=[(x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)]
    for i,(cx,cy,a0) in enumerate(cs):
        for k in range(A+1):
            a=math.radians(a0+90*k/A); out.append((cx+r*math.cos(a),cy+r*math.sin(a)))
        nxt=cs[(i+1)%4]; a=math.radians(a0+90); p=out[-1]; q=(nxt[0]+r*math.cos(a),nxt[1]+r*math.sin(a)); n=ny if i%2==0 else nx
        for k in range(1,n): out.append((p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n))
    return out
def rpoly(v,rad,A=14,N=12):
    n=len(v); arcs=[]
    for i in range(n):
        p0,p1,p2=Vector(v[i-1]),Vector(v[i]),Vector(v[(i+1)%n]); d1=(p0-p1).normalized(); d2=(p2-p1).normalized(); r=rad[i]
        c=p1+(d1+d2)*r; a1=p1+d1*r-c; a2=p1+d2*r-c; t1=math.atan2(a1.y,a1.x); da=math.atan2(a2.y,a2.x)-t1
        da=(da+math.pi)%(2*math.pi)-math.pi
        arcs.append([(c.x+r*math.cos(t1+da*k/A),c.y+r*math.sin(t1+da*k/A)) for k in range(A+1)])
    out=[]
    for i in range(n):
        out+=arcs[i]; p,q=arcs[i][-1],arcs[(i+1)%n][0]
        for k in range(1,N): out.append((p[0]+(q[0]-p[0])*k/N,p[1]+(q[1]-p[1])*k/N))
    return out
def foot(k,iso):
    """liefert ring(b,f,s,r) -> Punkte, Koordinaten relativ zur Kappenmitte"""
    B=P['base']
    if iso:
        w=1.5*U-U+B; h=U+B; d=.25*U
        def ring(b,f,s,r):
            x0,x1,y0,y1=-w/2+s,w/2-s,-h/2+f,h/2-b; ym=h/2-B+f
            return rpoly([(x0+d,y0),(x1,y0),(x1,y1),(x0,y1),(x0,ym),(x0+d,ym)],[r,r,r,r,min(r,3.3),1.3])
        return ring,w,h
    w=(k['u']-1)*U+B; h=(k['uy']-1)*U+B
    def bowed(b,f,s,r):
        pts=rrect(-w/2+s,w/2-s,-h/2+f,h/2-b,r,max(6,round(w/1.8)),max(6,round(h/1.8)))
        c=P['bow']*min(1,s/P['s']); hx,hy,yc=w/2-s,(h-f-b)/2,(f-b)/2
        return [(x+c*x/hx*(1-((y-yc)/hy)**2),y+c*(y-yc)/hy*(1-(x/hx)**2)) for x,y in pts]
    if STA: return bowed,w,h
    return (lambda b,f,s,r: rrect(-w/2+s,w/2-s,-h/2+f,h/2-b,r,max(6,round(w/1.8)),max(6,round(h/1.8)))),w,h
def skin(bm,rings,start=None):
    vs=[start] if start else []
    for r in rings: vs.append([bm.verts.new(p) for p in r])
    for a,b in zip(vs[:-1],vs[1:]):
        n=len(a)
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    return vs
def strip_cap(bm,ring,flip=False):
    f=bm.faces.new(ring if not flip else list(reversed(ring))); bmesh.ops.triangulate(bm,faces=[f],quad_method='BEAUTY',ngon_method='BEAUTY')
def finish(bm,name,uv=None):
    bm.normal_update(); me=bpy.data.meshes.new(name)
    if uv:
        lay=bm.loops.layers.uv.new('Legend'); w,h,(u0,v0,du,dv),z0=uv
        for fc in bm.faces:
            for l in fc.loops:
                l[lay].uv=(u0+du*(l.vert.co.x+w/2)/w, v0+dv*(l.vert.co.y+h/2)/h)
    for f in bm.faces: f.smooth=True
    for e in bm.edges:   # Kanten >35 Grad hart, sonst falsche Brechung/Glanz an Trennfuge und Boden
        if len(e.link_faces)==2: e.smooth=e.calc_face_angle(0)<math.radians(35)
    bm.to_mesh(me); bm.free(); return me

def build_sta(k,iso):
    H,tilt=ROWS[k['row']]
    if k['uy']==2 and not iso: tilt=(ROWS[k['row']][1]+ROWS['r%d'%(int(k['row'][1])-1)][1])/2
    if iso: H,tilt=10.5,-.5
    T=math.tan(math.radians(tilt)); ring,w,h=foot(k,iso); dish=0 if iso else P['dish']
    # Plateau-Grenzen fuer die glatte Mulde
    px=w/2-P['s']; cy=(P['f']-P['b'])/2; py=(h-P['f']-P['b'])/2; ex=max(0,px-6.9); ey=max(0,py-7.05)
    sag=0 if iso else (.2 if k['row']=='r1' else P['sag'])
    # Zylindrische Mulde: Oberkante UND Deckelfuge folgen dem Durchhang, sonst wirkt die Kappe von der Seite flach
    zt=lambda y:H+y*T-sag*(1-min(1,max(0,abs(y-cy)-ey)/(py-ey))**2)
    def sink(x,y):
        a=min(1,(max(0,abs(x)-ex)/(px-ex)))**2; b=min(1,(max(0,abs(y-cy)-ey)/(py-ey)))**2
        return dish*(1-a)*(1-b)
    def wall(t):    # t = Hoehenanteil
        g=t**P['pow']; r=P['rb']+(P['rt']-P['rb'])*g; return ring(P['b']*g,P['f']*g,P['s']*g,r)
    W3=lambda pts,z:[(x,y,z(x,y)) for x,y in pts]
    ts=1-P['lid']/H; t0=1-P['fil']/H
    # --- Deckel (opak)
    rings=[W3(wall(ts),lambda x,y:ts*zt(y)+.05)]
    for i in range(1,9):
        t=ts+(t0-ts)*i/8; rings.append(W3(wall(t),lambda x,y,t=t:t*zt(y)+.05*(1-i/8)))
    g0=t0**P['pow']; F=P['fil']
    for i in range(1,9):    # tangentialer Bezier Wand -> Deckflaeche
        q=i/8; A,B_,D=(1-q)**2,2*q*(1-q),q*q
        ins=lambda e:A*e*g0+B_*e+D*(e+F)
        z=lambda x,y:(A*t0+B_+D)*zt(y)-sink(x,y)*D
        rings.append(W3(ring(ins(P['b']),ins(P['f']),ins(P['s']),P['rt']-F*.35*q),z))
    top=lambda x,y:zt(y)-sink(x,y)
    lim=min(px,py)-F-.25; N=1 if iso else 12
    for i in range(1,N+1):
        d=F+(.4 if iso else lim*i/N); rings.append(W3(ring(P['b']+d,P['f']+d,P['s']+d,max(.12,(P['rt']-F*.35)*(1-i/N) if not iso else P['rt']-.5)),top))
    bm=bmesh.new(); v=skin(bm,rings); strip_cap(bm,v[-1]); strip_cap(bm,v[0],True)
    lid=finish(bm,'Lid_'+k['n'],(w,h,k['uv'],0))
    # --- Rauch-Unterteil: geschlossene Schale
    th=1.35; rs=[]
    for i in range(15):
        t=ts*i/14; rs.append(W3(wall(t),lambda x,y,t=t:t*zt(y)))
    def wall_in(t):
        g=t**P['pow']; return ring(P['b']*g+th,P['f']*g+th,P['s']*g+th,max(.8,P['rb']+(P['rt']-P['rb'])*g-th*.6))
    for i in range(14,-1,-1):
        t=ts*i/14; rs.append(W3(wall_in(t),lambda x,y,t=t:t*zt(y)))
    bm=bmesh.new(); v=skin(bm,rs); n=len(v[0])
    for i in range(n): bm.faces.new((v[-1][i],v[-1][(i+1)%n],v[0][(i+1)%n],v[0][i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    body=finish(bm,'Smoke_'+k['n']); 
    return lid,body,ts*H
def build_moa(k,iso):
    ring,w,h=foot(k,iso); H,wz=P['H'],P['wz']; iw=(P['base']-P['ww'])/2; it=(P['ww']-P['top'])/2; ds=0 if iso else P['dish']
    hx,hy=w/2-iw,h/2-iw; R=P['ww']/2; ex,ey=max(0,hx-R),max(0,hy-R)
    def dep(x,y):   # weich ueber Fillet und Plateau, laengs flach
        q=(max(0,abs(x)-ex)/R)**2+(max(0,abs(y)-ey)/R)**2; return ds*max(0,1-q)**1.5
    st=[(iw*t/8,wz*t/8,P['rb']+(P['rt']-P['rb'])*t/8*.35) for t in range(9)]
    for i in range(1,17):
        a=i/16*math.pi/2; st.append((iw+it*(1-math.cos(a)),wz+(H-wz)*math.sin(a),P['rb']+(P['rt']-P['rb'])*(.35+.65*math.sin(a))))
    rings=[[(x,y,z-(dep(x,y) if z>wz else 0)) for x,y in ring(d,d,d,r)] for d,z,r in st]
    d0=iw+it; lim=min(w,h)/2-d0-.25; N=1 if iso else 12
    for i in range(1,N+1):
        d=d0+(.4 if iso else lim*i/N); rings.append([(x,y,H-dep(x,y)) for x,y in ring(d,d,d,max(.12,P['rt']*(1-i/N)) if not iso else P['rt']-.3)])
    bm=bmesh.new(); v=skin(bm,rings); strip_cap(bm,v[-1]); strip_cap(bm,v[0],True)
    return finish(bm,'Cap_'+k['n'],(w,h,k['uv'],0)),None,H-2

# ---------- Materialien ----------
def lin(c): return tuple((v/255/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4) for v in c)+(1,)
def mat(n):
    m=bpy.data.materials.new(n); m.use_nodes=True; return m,m.node_tree,m.node_tree.nodes['Principled BSDF']
def simple(n,c,r,metal=0,**kw):
    m,nt,b=mat(n); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=metal
    for a,v in kw.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
img=bpy.data.images.load(f'{W}/{SET}_legends.png'); img.alpha_mode='STRAIGHT'
def cap_mat():
    m,nt,b=mat('Cap_PBT'); N=nt.nodes.new; K=nt.links.new
    uv=N('ShaderNodeUVMap'); uv.uv_map='Legend'; tx=N('ShaderNodeTexImage'); tx.image=img; tx.extension='CLIP'; tx.interpolation='Cubic'; K(uv.outputs[0],tx.inputs[0])
    ob=N('ShaderNodeAttribute'); ob.attribute_type='OBJECT'; ob.attribute_name='base'
    mx=N('ShaderNodeMix'); mx.data_type='RGBA'; K(tx.outputs['Alpha'],mx.inputs[0]); K(ob.outputs['Color'],mx.inputs[6]); K(tx.outputs['Color'],mx.inputs[7]); K(mx.outputs[2],b.inputs['Base Color'])
    b.inputs['Roughness'].default_value=.52; b.inputs['Specular IOR Level'].default_value=.36
    # nur helle Kappen streuen Licht im Material (Koernung/Weichheit wie PBT)
    b.inputs['Subsurface Weight'].default_value=.06; b.inputs['Subsurface Scale'].default_value=.5; b.inputs['Subsurface Radius'].default_value=(1,.8,.6)
    tc=N('ShaderNodeTexCoord'); ns=N('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=5.5; ns.inputs['Detail'].default_value=3; K(tc.outputs['Object'],ns.inputs['Vector'])
    bp=N('ShaderNodeBump'); bp.inputs['Strength'].default_value=.22; bp.inputs['Distance'].default_value=.05; K(ns.outputs[0],bp.inputs['Height']); K(bp.outputs[0],b.inputs['Normal'])
    return m
def smoke_mat():   # Rauchgrau-braun wie Prototyp IMG_8282, nicht orange
    m,nt,b=mat('Smoke_PC'); b.inputs['Base Color'].default_value=(.52,.45,.40,1); b.inputs['Roughness'].default_value=.17; b.inputs['Transmission Weight'].default_value=1; b.inputs['IOR'].default_value=1.52
    return m
M=dict(cap=cap_mat(),smoke=smoke_mat(),plate=simple('Plate',(.012,.012,.014),.45),house=simple('Switch_Housing',(.30,.29,.28) if STA else (.03,.03,.033),.45),stem=simple('Switch_Stem',(.22,.21,.20),.45),
       case=simple('Case_Alu',(.13,.133,.14) if STA else (.80,.76,.68),.38 if STA else .42,1 if STA else 0),ground=simple('Ground',(.5,.5,.5),.6))

# ---------- Bauen ----------
root=bpy.data.objects.new('Board',None); C['Case'].objects.link(root)
x0,y0,x1,y1=L['bounds']; cx,cy=(x0+x1)/2,(y0+y1)/2
def add(n,me,c,loc=(0,0,0),m=None):
    o=bpy.data.objects.new(n,me); C[c].objects.link(o); o.location=loc; o.parent=root
    if m: me.materials.clear(); me.materials.append(m)
    return o
def boxmesh(n,parts,bev=.25):
    bm=bmesh.new()
    for (sx,sy,sz,tx,ty,oz,taper) in parts:
        r=bmesh.ops.create_cube(bm,size=1)['verts']
        for v in r:
            top=v.co.z>0; f=taper if top else 1; v.co=Vector((v.co.x*sx*f+tx,v.co.y*sy*f+ty,oz+(sz if top else 0)))
    bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bev,segments=2,affect='EDGES',profile=.7); return finish(bm,n)
PL=-5.2
house=boxmesh('MX_Housing',[(14,14,2.0,0,0,PL,1),(13.6,13.6,4.6,0,0,PL+1.6,.78)]); house.materials.append(M['house'])
stem=boxmesh('MX_Stem',[(4.0,1.2,8.2,0,0,PL+5.5,1),(1.2,4.0,8.2,0,0,PL+5.5,1),(6.8,5.4,1.6,0,0,PL+5.6,1)],.12); stem.materials.append(M['stem'])
led=bpy.data.lights.new('LED','AREA'); led.shape='RECTANGLE'; led.size=11; led.size_y=2.5; led.color=(1.0,.42,.10); led.energy=0
stat=[]
for k in L['keys']:
    iso=k['n']==L['iso']
    if iso: k['u'],k['uy']=1.5,2.0
    # Kontrolle Flaechenfarbe: PDF-Fuellung ist massgeblich
    a,b,z=(build_sta if STA else build_moa)(k,iso)
    j=(random.uniform(-.05,.05),random.uniform(-.05,.05),random.uniform(-.06,.04)); loc=(k['x']-cx+j[0],k['y']-cy+j[1],j[2]); rz=math.radians(random.gauss(0,.22)/max(1,k['u']))
    o=add(k['n'],a,'Caps',loc,M['cap']); o.rotation_euler.z=rz; col=k['zone'] or k['pdfrgb']; o['base']=list(lin(col))[:3]
    for me in (a,b):
        if me:
            t=bmesh.new(); t.from_mesh(me); stat.append(sum(1 for e in t.edges if not e.is_manifold)); t.free()
    if STA and k['n'] in('key_f_r3','key_j_r3'):   # Fuehlstrich, Lage nach IMG_8345 (J)
        bar=bpy.data.meshes.new('Homing'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=12,radius=.28)
        for v in bm.verts: v.co.x+=1.15*(1 if v.co.x>0 else -1 if v.co.x<0 else 0); v.co.z*=1.1
        for f in bm.faces: f.smooth=True
        bm.loops.layers.uv.new('Legend')   # UV (0,0) = transparent, also reine Kappenfarbe
        bm.to_mesh(bar); bm.free(); h=add('homing_'+k['n'],bar,'Caps',(loc[0],loc[1]-4.2,ROWS['r3'][0]-.27+loc[2]),M['cap']); h['base']=list(lin(col))[:3]
    if b: s=add('smoke_'+k['n'],b,'Smoke',loc,M['smoke']); s.rotation_euler.z=rz
    sx=(.125*U) if iso else 0
    pos=(k['x']-cx+sx,k['y']-cy)
    add('sw_'+k['n'],house,'Switches',(*pos,0)); st=add('stem_'+k['n'],stem,'Switches',(*pos,0)); st.scale.z=1
    xs=[0] if max(k['u'],k['uy'])<2 else ([-U*.62,0,U*.62] if k['u']<4 else [i*U*.95 for i in(-2.5,-1.5,-.5,.5,1.5,2.5)])
    for dx in xs:
        lo=bpy.data.objects.new('LED',led); C['LEDs'].objects.link(lo); lo.parent=root
        lo.location=(pos[0]+(0 if k['uy']==2 else dx),pos[1]+(dx if k['uy']==2 else 0)-6.3,.6); lo.rotation_euler=(math.radians(168),0,0)
        lo.visible_camera=lo.visible_transmission=lo.visible_glossy=False
print('NONMANIFOLD',sum(stat),'MESHES',len(stat))
# Gehaeuse: 2D-Kurve mit echten Ausschnitten, extrudiert + gefast
def spline(cu,pts,r,inset=0):
    n=len(pts); ln=[(Vector(pts[(i+1)%n])-Vector(pts[i])).length for i in range(n)]
    pp=rpoly(pts,[min(r,ln[i]*.45,ln[i-1]*.45) for i in range(n)],A=10,N=2); s=cu.splines.new('POLY'); s.points.add(len(pp)-1)
    for q,(x,y) in zip(s.points,pp): q.co=(x,y,0,1)
    s.use_cyclic_u=True
def slab(n,outer,ro,holes,z0,z1,bev,m):
    cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; spline(cu,outer,ro)
    for hh in holes: spline(cu,hh,1.0)
    cu.extrude=(z1-z0)/2-bev; cu.bevel_depth=bev; cu.bevel_resolution=4; cu.offset=-bev; cu.materials.append(m)
    t=bpy.data.objects.new(n+'_c',cu); C['Case'].objects.link(t); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(t)
    b=bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b,verts=b.verts,dist=1e-3); bmesh.ops.dissolve_degenerate(b,edges=b.edges,dist=1e-4); bmesh.ops.recalc_face_normals(b,faces=b.faces)
    for f in b.faces: f.smooth=abs(f.normal.z)<.999
    for e in b.edges:
        if len(e.link_faces)==2: e.smooth=e.calc_face_angle(0)<math.radians(25) and all(f.smooth for f in e.link_faces)
    b.to_mesh(me); b.free(); me.name=n; me.materials.clear(); me.materials.append(m)
    o=bpy.data.objects.new(n,me); C['Case'].objects.link(o); o.parent=root; o.location.z=(z0+z1)/2; return o
bz=11; X,Y=(x1-x0)/2+bz,(y1-y0)/2+bz
rect=lambda X,Y:[(-X,-Y),(X,-Y),(X,Y),(-X,Y)]
def ccw(p): return p if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))>0 else p[::-1]
holes=[ccw([(x-cx,y-cy) for x,y in hh]) for hh in L['holes']]
TOP=2.6 if STA else 2.2
slab('Case_Top',rect(X,Y),7,holes,-9,TOP,1.1,M['case']); slab('Case_Bottom',rect(X-.35,Y-.35),6.7,[],-21,-9.35,1.6,M['case'])
bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); 
for v in bm.verts: v.co=Vector((v.co.x*(2*X-8),v.co.y*(2*Y-8),v.co.z*1.5+PL-.75))
add('Plate',finish(bm,'Plate'),'Case',(0,0,0),M['plate']); bpy.data.meshes['Plate'].shade_flat()
root.rotation_euler.x=math.radians(5)
low=-21*math.cos(math.radians(5))-Y*math.sin(math.radians(5)); root.location.z=-low+1.2
# Hohlkehle
bm=bmesh.new(); pr=[(-1600,0),(900,0)]+[(900+600*math.sin(a),600-600*math.cos(a)) for a in [i/20*math.pi/2 for i in range(1,21)]]+[(1500,2600)]
rows=[[bm.verts.new((x,y,z)) for x in(-4000,4000)] for y,z in pr]
for a,b in zip(rows[:-1],rows[1:]): bm.faces.new((a[0],a[1],b[1],b[0]))
g=bpy.data.objects.new('Ground',finish(bm,'Ground')); g.data.materials.append(M['ground']); C['Studio'].objects.link(g)
bpy.ops.file.pack_all(); 
sc.render.engine='CYCLES'; bpy.ops.wm.save_as_mainfile(filepath=OUT); print('SAVED',OUT)
