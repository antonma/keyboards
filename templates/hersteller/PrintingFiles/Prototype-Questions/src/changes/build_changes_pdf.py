import sys,io,os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,Image as RLImage,KeepTogether,PageBreak,Table,TableStyle,HRFlowable)
D=os.path.dirname(os.path.abspath(__file__)); IMG=D+'/img/'
OUT=os.path.join(os.path.dirname(os.path.dirname(D)),'DELTASET_Alpine_STA_v2_changes_EN-CN.pdf')
pdfmetrics.registerFont(TTFont('YH','C:/Windows/Fonts/msyh.ttc',subfontIndex=0))
pdfmetrics.registerFont(TTFont('YHB','C:/Windows/Fonts/msyhbd.ttc',subfontIndex=0))
pdfmetrics.registerFontFamily('YH',normal='YH',bold='YHB',italic='YH',boldItalic='YHB')
INK=colors.Color(.1,.1,.12);GREY=colors.Color(.4,.4,.45)
st=dict(
 title=ParagraphStyle('t',fontName='YHB',fontSize=17,leading=22,textColor=INK,spaceAfter=0),
 title2=ParagraphStyle('t2',fontName='YHB',fontSize=14,leading=19,textColor=GREY,spaceAfter=8),
 h1=ParagraphStyle('h1',fontName='YHB',fontSize=13,leading=17,textColor=INK,spaceBefore=8,spaceAfter=0,keepWithNext=1),
 h1cn=ParagraphStyle('h1c',fontName='YHB',fontSize=11.5,leading=15,textColor=GREY,spaceAfter=4,keepWithNext=1),
 body=ParagraphStyle('b',fontName='YH',fontSize=10,leading=14,textColor=INK,spaceAfter=0),
 cn=ParagraphStyle('c',fontName='YH',fontSize=9.5,leading=13.5,textColor=GREY,spaceAfter=4),
 cap=ParagraphStyle('cap',fontName='YH',fontSize=8.5,leading=11.5,textColor=GREY,spaceBefore=2,spaceAfter=6),
 cell=ParagraphStyle('cell',fontName='YH',fontSize=9.5,leading=13,textColor=INK),
)
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def P(t,s='body'): return Paragraph(esc(t),st[s])
def img(name,cap_en,cap_cn,maxw=170*mm,maxh=95*mm):
    p=IMG+name; w,h=Image.open(p).size; ww=maxw; hh=ww*h/w
    if hh>maxh: hh=maxh; ww=hh*w/h
    return KeepTogether([RLImage(p,width=ww,height=hh),P(cap_en,'cap'),Paragraph(esc(cap_cn),ParagraphStyle('x',parent=st['cap'],spaceBefore=0))])
def tbl(rows):
    data=[[Paragraph('<b>Key / 按键</b>',st['cell']),Paragraph('<b>Moved / 移动</b>',st['cell'])]]+[[Paragraph(esc(a),st['cell']),Paragraph(esc(b),st['cell'])] for a,b in rows]
    t=Table(data,colWidths=[105*mm,65*mm])
    t.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),.4,colors.Color(.8,.8,.82)),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),2.5),('BOTTOMPADDING',(0,0),(-1,-1),2.5),('BACKGROUND',(0,0),(-1,0),colors.Color(.93,.93,.95))]))
    return t
s=[]
s+=[P('Alpine STA print file v2 – changes','title'),P('Alpine STA 打印文件 v2 – 修改说明','title2'),HRFlowable(width='100%',color=GREY,thickness=.6,spaceAfter=6)]
s+=[P('Reference for all changes: 外框 (outline), as confirmed.'),P('所有修改以 外框 为准。','cn'),P('Please check before printing.'),P('请在印刷前检查。','cn')]
s+=[P('1. Keys aligned to their STA row','h1'),P('1. 按键对齐各自的 STA 行','h1cn'),
    P('外框, print area and legend moved together, vertical only. Rule: 外框 top minus 图层 1 top equals the value of the other keys of the same STA row (r6 −1.55, r4 −0.69, r3 −0.23, r2 +0.13 mm).'),
    P('外框、打印区域和图例一起移动，仅垂直方向。规则：外框顶边减去 图层 1 顶边，等于同一 STA 行其他按键的数值（r6 −1.55，r4 −0.69，r3 −0.23，r2 +0.13 mm）。','cn'),Spacer(1,3),
    tbl([('F12 (r6)','0.37 mm down / 下移'),('Einf, Entf, Exit (r6)','0.32 mm up / 上移'),('Empty (r6)','0.34 mm up / 上移'),('Bild↑ (r4)','0.39 mm down / 下移'),
         ('Bild↑, Bild↓, Ende, Entf (r3)','0.38 mm down / 下移'),('# (r3)','0.36 mm down / 下移'),('Bild↓, Ende (r2), "<", 1u Shift (r2)','0.37 mm down / 下移')]),Spacer(1,6),
    img('c1_rows.png','Before and after (green dashed). Number = move in mm, + = down.','前后对比（绿色虚线）。数字 = 移动毫米数，+ = 下移。',maxh=120*mm),PageBreak()]
s+=[P('2. Print area centred on 外框','h1'),P('2. 打印区域相对 外框 居中','h1cn'),P('CapsLock 0.89 mm up; "<" 0.39 mm left.'),P('CapsLock 上移 0.89 mm；"<" 左移 0.39 mm。','cn'),Spacer(1,3),
    img('c2_caps_less.png','Print area before (dashed) and after (solid).','打印区域：修改前（虚线）和修改后（实线）。',maxh=70*mm)]
s+=[P('3. Legends moved lower','h1'),P('3. 图例下移','h1cn'),P('Numpad Enter, ISO Enter, Numpad "+": legend now 6.00 mm below the top of 外框 (was 2.78 / 2.61 mm).'),
    P('数字键盘 Enter、ISO Enter、数字键盘 "+"：图例现在位于 外框 顶边下方 6.00 mm（原为 2.78 / 2.61 mm）。','cn'),Spacer(1,3),
    img('c3_legend_6mm.png','Legend position before (grey) and after (dark).','图例位置：修改前（灰色）和修改后（深色）。',maxh=60*mm)]
s+=[P('4. Nothing else changed','h1'),P('4. 其他均未改动','h1cn'),P('图层 1, 定位孔 and all other keys are unchanged.'),P('图层 1、定位孔 及所有其他按键均未改动。','cn')]
def footer(c,doc):
    c.saveState(); c.setFont('YH',8); c.setFillColor(GREY)
    c.drawString(20*mm,10*mm,'DELTASET Alpine STA v2 – changes / 修改说明'); c.drawRightString(190*mm,10*mm,'%d'%doc.page); c.restoreState()
doc=BaseDocTemplate(OUT,pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=16*mm,bottomMargin=16*mm,title='DELTASET Alpine STA v2 - changes',author='Anton')
doc.addPageTemplates([PageTemplate(id='p',frames=[Frame(20*mm,16*mm,170*mm,A4[1]-32*mm,id='f',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer)])
doc.build(s)
import fitz
d=fitz.open(OUT); print(OUT,len(d))
for i,p in enumerate(d): p.get_pixmap(dpi=90).save('d:/tmp/chg_%d.png'%(i+1))
