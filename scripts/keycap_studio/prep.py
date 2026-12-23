# Texturen (900 dpi, Alpha) + Layout-JSON aus Release-PDF und alter Szene
import fitz,sys,json,numpy as np
from pathlib import Path
from PIL import Image
from shapely.geometry import box
from shapely.ops import unary_union
Image.MAX_IMAGE_PIXELS=None
ROOT=Path(__file__).resolve().parents[2]; R=str(ROOT/'templates/release')+'/'
DIR=dict(alpine=ROOT/'templates/hersteller/Alpine/render',hello=ROOT/'templates/hersteller/Hello/render')
ONLY=sys.argv[1:] or list(DIR)
CFG=dict(alpine=(R+'alpine/139_2026-10-05/DELTASET_Alpine_139.pdf',['Images','Alphas_Alpine'],'底色',(7016,6294),(7016,6294)),
         hello=(R+'hello-moa/v1.36_2026-10-05/DELTASET_Hello_MOA_v1.36.pdf',['images','Alphas_MOA'],'底层',(6020,4986),None))
def layer(pdf,on):
    d=fitz.open(pdf); g=d.get_ocgs()
    keep=[x for x,v in g.items() if v['name'] in on or v['name'].endswith('_pixels')]
    d.set_layer(-1,on=keep,off=[x for x in g if x not in keep]); return fitz.open('pdf',d.tobytes())
def clip(p,b,dpi):
    q=72/300; px=p.get_pixmap(dpi=dpi,clip=fitz.Rect(*[c*q for c in b]),alpha=True)
    a=np.frombuffer(px.samples,np.uint8).reshape(px.height,px.width,4).astype(np.float32)
    al=a[...,3:4]/255; a[...,:3]=np.where(al>0,a[...,:3]/np.maximum(al,1e-3),0); return np.clip(a,0,255).astype(np.uint8)
def bleed(a):
    # Farbe in transparente Nachbarpixel ziehen, sonst dunkle Saeume
    from PIL import ImageFilter
    al=a[...,3]>8; rgb=a[...,:3].copy()
    for _ in range(3):
        pad=np.zeros_like(rgb,np.uint16); cnt=np.zeros(al.shape,np.uint8)
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
            s=np.roll(al,(dy,dx),(0,1)); pad+=np.roll(rgb,(dy,dx),(0,1)).astype(np.uint16)*s[...,None]; cnt+=s
        m=(~al)&(cnt>0); rgb[m]=(pad[m]/cnt[m][:,None]).astype(np.uint8); al=al|m
    a[...,:3]=rgb; return a
for n,(pdf,on,facelayer,_,_) in CFG.items():
    if n not in ONLY: continue
    S=DIR[n]
    keys=json.load(open(f'{S}/{n}_keys.json'))
    if n=='hello':      # alte Board-PNG hatte andere Pixelmasse: aus 214.2 px Face-Breite zurueckrechnen
        a=[k for k in keys if k['n']=='key_a'][0]; sx,sy=214.2/a['px'][2],214.2/a['px'][3]
        for k in keys: k['px']=[k['px'][0]*sx,k['px'][1]*sy,k['px'][2]*sx,k['px'][3]*sy]
    f=layer(pdf,[facelayer])[0].get_pixmap(dpi=300,alpha=True); fa=np.frombuffer(f.samples,np.uint8).reshape(f.height,f.width,4)
    bad=0; off=[]
    for k in keys:      # Kontrolle: Face-Box gegen PDF
        x,y,w,h=k['px']; cx,cy=int(x+w/2),int(y+h/2)
        ro=fa[cy,:,3]>128; l=cx
        while l>0 and ro[l-1]: l-=1
        co=fa[:,cx,3]>128; t=cy
        while t>0 and co[t-1]: t-=1
        off.append((l-x,t-y)); k['pdfrgb']=fa[int(y+h*.93),int(x+w*.5),:3].tolist()
    o=np.array(off); print(n,'Face-Versatz px median',np.median(o,0),'max',np.abs(o-np.median(o,0)).max(0))
    dx,dy=np.median(o,0)
    if n=='hello':
        for k in keys:   # echte Face-Box direkt im PDF messen (rechte/obere Kante, ISO-L-Form sicher)
            x,y,w,h=k['px']; x+=dx; y+=dy; cx,cy=int(x+w*.7),int(y+h*.4)
            ro=fa[cy,:,3]>128; r=cx
            while ro[r+1]: r+=1
            co=fa[:,cx,3]>128; t=cy
            while co[t-1]: t-=1
            k['px']=[r+1-w,t,w,h]
        print('hello iso',[k['px'] for k in keys if k['n']=='key_enter_iso'],[k['px'] for k in keys if k['n'] in('key_a','key_space','key_numpad_0')])
    main=[k for k in keys if k['px'][1]<2500]; sp=[k for k in keys if k['px'][1]>=2500]
    bb=lambda L:(min(k['px'][0] for k in L)-20,min(k['px'][1] for k in L)-20,max(k['px'][0]+k['px'][2] for k in L)+20,max(k['px'][1]+k['px'][3] for k in L)+20)
    p=layer(pdf,on)[0]; B1,B2=bb(main),bb(sp); A1,A2=clip(p,B1,900),clip(p,B2,900)
    W=max(A1.shape[1],A2.shape[1]); H=A1.shape[0]+A2.shape[0]; T=np.zeros((H,W,4),np.uint8); T[:A1.shape[0],:A1.shape[1]]=A1; T[A1.shape[0]:,:A2.shape[1]]=A2
    Image.fromarray(bleed(T)).save(f'{S}/{n}_legends.png',compress_level=3); print(W,H)
    for L,B,y0 in((main,B1,0),(sp,B2,A1.shape[0])):
        for k in L:
            x,y,w,h=k['px']; k['uv']=[(x-B[0])*3/W,1-((y+h-B[1])*3+y0)/H,w*3/W,h*3/H]   # u0,v0(unten),du,dv
    # Gehaeuse-Ausschnitte
    U=19.05
    iso=[k for k in keys if 'iso' in k['n'].lower()][0]
    polys=[]
    for k in keys:
        if k is iso:
            x,y=k['x'],k['y']; w,h=1.5*U/2,U; polys+= [box(x-w,y,x+w,y+h),box(x-w+.25*U,y-h,x+w,y+h)]; continue
        w,h=k['u']*U/2,k['uy']*U/2; polys.append(box(k['x']-w,k['y']-h,k['x']+w,k['y']+h))
    un=unary_union([q.buffer(1.3,join_style=2) for q in polys]).buffer(-.6,join_style=2)
    # schmale Stege (<3.5 mm) schliessen
    un=un.buffer(1.7,join_style=2).buffer(-1.7,join_style=2)
    un=un.simplify(.45)
    gs=list(un.geoms) if un.geom_type=='MultiPolygon' else [un]
    print('Ausschnitte',len(gs),[tuple(round(v,1) for v in g.bounds) for g in gs])
    b=un.bounds; json.dump(dict(keys=keys,holes=[[list(c) for c in g.simplify(.02).exterior.coords[:-1]] for g in gs],bounds=b,iso=iso['n']),open(f'{S}/{n}_layout.json','w'))
    print({tuple(k['pdfrgb']):tuple(k['zone'] or ()) for k in keys})
