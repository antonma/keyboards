import sys,io,os,csv
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
import fitz
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__)); DATA=os.path.join(H,'..','data'); IMG=os.path.join(H,'img')
SRC=r'D:\repos\GitHub\keyboards\templates\hersteller\PrintingFiles\korrektur_2026-10-30\DELTASET_Alpine_STA_correction_test_final.pdf'
DPI=250; PX=DPI/25.4
def F(sz,b=False): return ImageFont.truetype('C:/Windows/Fonts/msyh%s.ttc'%('bd' if b else ''),sz)
MAG=(240,0,190);CYA=(0,170,235);GRN=(0,160,0);ORA=(255,140,0);INK=(30,30,35)
TARGET={'r6':-1.55,'r4':-0.69,'r3':-0.23,'r2':0.13}
L1={r['key']:r for r in csv.DictReader(open(DATA+'/layer1_rows.csv',encoding='utf-8'))}
OF={r['key']:r for r in csv.DictReader(open(DATA+'/alpine_frame_offsets.csv',encoding='utf-8'))}
pg=fitz.open(SRC)[0]
def render(x0,x1,y0,y1):
    k=0.352778
    clip=fitz.Rect(x0/k,y0/k,x1/k,y1/k)
    pix=pg.get_pixmap(dpi=DPI,clip=clip,alpha=False)
    return Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
def keys_in(x0,x1,y0,y1):
    out=[]
    for n,l in L1.items():
        if not l['x0'] or n not in OF or not OF[n]['kw_mm']: continue
        cx=(float(l['x0'])+float(l['x1']))/2; ty=float(l['y0'])
        if x0<=cx<=x1 and y0<=ty<=y1: out.append(n)
    return out
def panel(title,x0,x1,y0,y1):
    im=render(x0,x1,y0,y1); d=ImageDraw.Draw(im)
    X=lambda v:(v-x0)*PX; Y=lambda v:(v-y0)*PX
    lab=[]
    for n in keys_in(x0,x1,y0,y1):
        l=L1[n]; o=OF[n]; rs=l['row_suffix']
        if rs not in TARGET or n in ('key_1.75u_shift_r2','key_1.25u_shift_r2'): continue
        w=float(o['kw_mm']);h=float(o['kh_mm'])
        cx=(float(l['x0'])+float(l['x1']))/2+float(o['dxF']); t=float(l['y0'])+float(o['tdiff_k_minus_f'])
        ta=float(l['y0'])+TARGET[rs]; sh=ta-t
        d.rectangle([X(float(l['x0'])),Y(float(l['y0'])),X(float(l['x1'])),Y(float(l['y1']))],outline=MAG,width=3)
        d.rectangle([X(cx-w/2),Y(t),X(cx+w/2),Y(t+h)],outline=CYA,width=3)
        if abs(sh)>0.15:
            x1_,y1_,x2_,y2_=X(cx-w/2),Y(ta),X(cx+w/2),Y(ta+h)
            for a in range(int(x1_),int(x2_),14):
                for yy in (y1_,y2_): d.line([a,yy,min(a+8,x2_),yy],fill=GRN,width=4)
            for a in range(int(y1_),int(y2_),14):
                for xx in (x1_,x2_): d.line([xx,a,xx,min(a+8,y2_)],fill=GRN,width=4)
            lab.append((X(cx),Y(t+h)+10,'%+.2f mm'%sh))
    f=F(34,True)
    for cx,y,s in lab:
        w=d.textlength(s,font=f); d.rectangle([cx-w/2-4,y-2,cx+w/2+4,y+46],fill=(255,255,255)); d.text((cx-w/2,y),s,font=f,fill=GRN)
    return im,title
pa_=[panel('Top extra row (left)',64,277,131,154),panel('Top extra row (right)',277,490,131,154),panel('F row, right',300,490,152,176),panel('A row, right',330,440,225,249),panel('Y row, right',330,440,246,270)]
pad=18; fh=F(52,True); fl=F(46)
CW=int(225*PX)+2*pad
def stack(rows):
    pass
items=[]  # (img,title) rows; last two share a row
Hh=70+sum(pa_[i][0].height+80 for i in range(3))+max(pa_[3][0].height,pa_[4][0].height)+80+20
out=Image.new('RGB',(CW,Hh),'white'); d=ImageDraw.Draw(out)
d.text((pad,6),'magenta = 图层 1 (base frame) · cyan = 外框 before · green dashed = 外框 after · + = down',font=fl,fill=INK)
y=70
for im,t in pa_[:3]:
    d.text((pad,y),t,font=fh,fill=INK); y+=68; out.paste(im,(pad,y)); y+=im.height+12
x=pad; yy=y
for im,t in pa_[3:]:
    d.text((x,yy),t,font=fh,fill=INK); out.paste(im,(x,yy+68)); x+=im.width+60
y=yy+68+max(pa_[3][0].height,pa_[4][0].height)+10
out=out.crop((0,0,CW,y))
out.save(IMG+'/c1_rows.png'); print('c1',out.size)

# b) CapsLock and "<"
def draw_pair(d,ox,oy,sc,pa,fr,dx,dy,title,tag):
    # pa=print area (x0,x1,y0,y1), fr=外框; before dashed grey-orange, after solid orange
    pass
def small(name,items,W=1500,Hh=640):
    # items: list of (title, frame box, print box before, shift (dx,dy) mm)
    im=Image.new('RGB',(W,Hh),'white'); d=ImageDraw.Draw(im)
    d.text((20,8),'orange = print area (打印)  ·  cyan = 外框  ·  dashed = before  ·  solid = after',font=F(30),fill=INK)
    n=len(items); cw=W//n
    for i,(t,fr,pa,(sx,sy),lab) in enumerate(items):
        w=pa[1]-pa[0]+6; h=pa[3]-pa[2]+6
        sc=min((cw-60)/w,(Hh-190)/h)
        cx=(pa[0]+pa[1])/2; cy=(pa[2]+pa[3])/2
        ox=i*cw+cw/2; oy=Hh/2+20
        P=lambda x,y:(ox+(x-cx)*sc,oy+(y-cy)*sc)
        def box(b,col,dash=False,wd=4):
            x0,y0=P(b[0],b[2]);x1,y1=P(b[1],b[3])
            if not dash: d.rectangle([x0,y0,x1,y1],outline=col,width=wd); return
            for a in range(int(x0),int(x1),20):
                for yy in (y0,y1): d.line([a,yy,min(a+10,x1),yy],fill=col,width=wd)
            for a in range(int(y0),int(y1),20):
                for xx in (x0,x1): d.line([xx,a,xx,min(a+10,y1)],fill=col,width=wd)
        box(fr,CYA,False,5)
        box(pa,ORA,True)
        box((pa[0]+sx,pa[1]+sx,pa[2]+sy,pa[3]+sy),ORA,False,5)
        d.text((ox-d.textlength(t,font=F(36,True))/2,52),t,font=F(36,True),fill=INK)
        s=lab; d.text((ox-d.textlength(s,font=F(34,True))/2,Hh-62),s,font=F(34,True),fill=GRN)
    im.save(IMG+'/'+name)
fl_=OF['key_less_r2']; ll=L1['key_less_r2']
lcx=(float(ll['x0'])+float(ll['x1']))/2+float(fl_['dxF']); lt=float(ll['y0'])+float(fl_['tdiff_k_minus_f'])
lfr=(lcx-float(fl_['kw_mm'])/2,lcx+float(fl_['kw_mm'])/2,lt,lt+float(fl_['kh_mm']))
lpa=(442.41,462.41,130.98,150.98)
print('less centre diff',(lpa[0]+lpa[1])/2-lcx)
cfr=(68.91,97.84,228.14,242.76); cpa=(65.38,101.38,226.34,246.34)
small('c2_caps_less.png',[('CapsLock',cfr,cpa,(0,-0.89),'0.89 mm up'),('"<"',lfr,lpa,(-0.39,0),'0.39 mm left')])
# c) enter / plus legend
def legimg():
    ks=[('Numpad "+"','key_numpad_plus_r4_r3',2.61),('Numpad Enter','key_numpad_enter_r2_r1',2.78),('ISO Enter','key_ISO_Enter_r4_r3',2.78)]
    W,Hh=1700,900; im=Image.new('RGB',(W,Hh),'white'); d=ImageDraw.Draw(im)
    d.text((20,8),'cyan = 外框  ·  grey = legend before  ·  dark = legend after (6.00 mm below top of 外框)',font=F(30),fill=INK)
    sc=13; cw=W//3
    for i,(t,k,bef) in enumerate(ks):
        o=OF[k]; w=float(o['kw_mm']);h=float(o['kh_mm']); ox=i*cw+60; oy=110
        d.text((i*cw+cw/2-d.textlength(t,font=F(36,True))/2,56),t,font=F(36,True),fill=INK)
        d.rectangle([ox,oy,ox+w*sc,oy+h*sc],outline=CYA,width=5)
        lx=ox+w*sc/2-2*sc; lw=4*sc
        d.rectangle([lx,oy+bef*sc,lx+lw,oy+bef*sc+3.2*sc],outline=(150,150,150),width=4)
        d.rectangle([lx,oy+6*sc,lx+lw,oy+6*sc+3.2*sc],fill=(45,50,60))
        xm=ox+w*sc+14
        d.line([xm,oy,xm,oy+6*sc],fill=GRN,width=5); d.line([xm-8,oy,xm+8,oy],fill=GRN,width=5); d.line([xm-8,oy+6*sc,xm+8,oy+6*sc],fill=GRN,width=5)
        d.text((xm+14,oy+6*sc/2-8),'6.00 mm',font=F(30,True),fill=GRN)
        d.text((xm+14,oy+6*sc/2-48),'was %.2f'%bef,font=F(26),fill=(110,110,110))
    im.crop((0,0,W,110+int(34*sc)+30)).save(IMG+'/c3_legend_6mm.png')
legimg()
