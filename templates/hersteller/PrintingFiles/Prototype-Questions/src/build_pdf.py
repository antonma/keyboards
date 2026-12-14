import re,sys,io,os
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
from PIL import Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,Image as RLImage,KeepTogether,CondPageBreak,Table,TableStyle,HRFlowable)
from reportlab.graphics.shapes import Drawing,Rect,Line
D=os.path.dirname(os.path.abspath(__file__)); S=D  # src/ holds the text, images.md and img/
OUT=os.path.join(os.path.dirname(D),'DELTASET_Alpine_Prototype_Questions_EN-CN_draft.pdf')
pdfmetrics.registerFont(TTFont('YH','C:/Windows/Fonts/msyh.ttc',subfontIndex=0))
pdfmetrics.registerFont(TTFont('YHB','C:/Windows/Fonts/msyhbd.ttc',subfontIndex=0))
pdfmetrics.registerFontFamily('YH',normal='YH',bold='YHB',italic='YH',boldItalic='YHB')
ORANGE=colors.Color(1,.55,0);CYAN=colors.Color(0,.75,.94);MAG=colors.Color(.94,0,.75);RED=colors.Color(.86,0,0)
INK=colors.Color(.1,.1,.12);GREY=colors.Color(.4,.4,.45)
st=dict(
 title=ParagraphStyle('t',fontName='YHB',fontSize=19,leading=24,textColor=INK,spaceAfter=2),
 title2=ParagraphStyle('t2',fontName='YHB',fontSize=15,leading=20,textColor=GREY,spaceAfter=10),
 h1=ParagraphStyle('h1',fontName='YHB',fontSize=14,leading=18,textColor=INK,spaceBefore=4,spaceAfter=1,keepWithNext=1),
 h1cn=ParagraphStyle('h1c',fontName='YHB',fontSize=12,leading=16,textColor=GREY,spaceAfter=5,keepWithNext=1),
 h0=ParagraphStyle('h0',fontName='YHB',fontSize=14,leading=18,textColor=RED,spaceBefore=4,spaceAfter=1,keepWithNext=1),
 h0cn=ParagraphStyle('h0c',fontName='YHB',fontSize=12,leading=16,textColor=RED,spaceAfter=5,keepWithNext=1),
 sub=ParagraphStyle('s',fontName='YHB',fontSize=10,leading=14,textColor=INK,spaceBefore=5,spaceAfter=1,keepWithNext=1),
 body=ParagraphStyle('b',fontName='YH',fontSize=9.5,leading=14,textColor=INK,spaceAfter=3),
 bul=ParagraphStyle('bl',fontName='YH',fontSize=9.5,leading=14,textColor=INK,leftIndent=14,firstLineIndent=-10,spaceAfter=1.5),
 cap=ParagraphStyle('c',fontName='YH',fontSize=8.5,leading=11.5,textColor=GREY,spaceBefore=2,spaceAfter=8),
)
def esc(t): return t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def md(t):
    t=esc(t); return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
CAP={}
for l in open(D+'/images.md',encoding='utf-8'):
    if l.startswith('| ') and not l.startswith('| File') and not l.startswith('|---'):
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)>=4: CAP[c[0]]=c[3]
def image(name,maxw=150*mm,maxh=80*mm):
    p=D+'/img/'+name; w,h=Image.open(p).size
    ww=min(maxw,w*25.4/120*mm); hh=ww*h/w
    if hh>maxh: hh=maxh; ww=hh*w/h
    return KeepTogether([RLImage(p,width=ww,height=hh),Paragraph(esc(CAP.get(name,''))+' <font color="#888888">(%s)</font>'%name,st['cap'])])
def sw(col,line=False):
    d=Drawing(26,12)
    if line: d.add(Line(0,6,26,6,strokeColor=col,strokeWidth=2))
    else: d.add(Rect(1,1,24,10,strokeColor=col,fillColor=None,strokeWidth=2))
    return d
def legend():
    rows=[[sw(ORANGE),Paragraph('<b>orange</b> = print area (打印)',st['body'])],
          [sw(CYAN),Paragraph('<b>cyan</b> = top-face outline (外框)',st['body'])],
          [sw(MAG),Paragraph('<b>magenta</b> = base frame (图层 1)',st['body'])],
          [sw(RED,True),Paragraph('<b>red line</b> = reference line (print area edge of the neighbour keys)',st['body'])]]
    t=Table(rows,colWidths=[10*mm,150*mm]); t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),1),('BOTTOMPADDING',(0,0),(-1,-1),1)]))
    note=Paragraph('外框 and 图层 1 are empty in the PDF export of the file; they are drawn in the images from their coordinates in the .af file. / 导出的 PDF 中 外框 和 图层 1 是空的，图中根据 .af 文件中的坐标绘制。',st['cap'])
    return KeepTogether([Paragraph('Colour code in the images / 图片颜色说明',st['sub']),t,note])
lines=open(S+'/tina_questions_text.md',encoding='utf-8').read().split('\n')
story=[]; buf=[]; legend_done=False; cur0=False; titles=[]
def flush():
    global buf
    if buf:
        story.append(Paragraph('<br/>'.join(md(b) for b in buf),st['body'])); buf=[]
for l in lines:
    l=l.rstrip()
    if not l.strip(): flush(); continue
    if l.startswith('# '): titles.append(l[2:]); continue
    if l.strip()=='---': flush(); continue
    if l.startswith('## '):
        flush(); h=l[3:]
        if titles and not story:
            story+=[Paragraph(esc(titles[0]),st['title']),Paragraph(esc(titles[1]) if len(titles)>1 else '',st['title2']),HRFlowable(width='100%',color=GREY,thickness=.6,spaceAfter=8)]
        if h.startswith('Intro'): continue
        if h.startswith('Closing'):
            story+=[CondPageBreak(60*mm),Spacer(1,6),Paragraph('Closing / 结束语',st['h1'])]; continue
        if h.startswith('Point'):
            if not legend_done: story.append(legend()); legend_done=True
            cur0=h.startswith('Point 0')
            story+=[CondPageBreak(A4[1]/3),Spacer(1,8),Paragraph(esc(h),st['h0' if cur0 else 'h1'])]
        elif h.startswith('第'):
            story.append(Paragraph(esc(h),st['h0cn' if cur0 else 'h1cn']))
        continue
    if l.startswith('Images:'): continue
    if l.startswith('IMAGES:'):
        flush(); v=l[7:].strip()
        if v.startswith('(none)'): continue
        story.append(Spacer(1,4))
        for n in [x.strip() for x in v.split(',') if x.strip()]: story.append(image(n))
        continue
    m=re.fullmatch(r'\*\*(.+)\*\*',l.strip())
    if m: flush(); story.append(Paragraph(esc(m.group(1)),st['sub'])); continue
    m2=re.match(r'^(- |\d+\. )(.*)',l)
    if m2:
        flush(); lab='•' if m2.group(1)=='- ' else m2.group(1).strip()
        story.append(Paragraph(lab+'&nbsp;&nbsp;'+md(m2.group(2)),st['bul'])); continue
    buf.append(l)
flush()
def footer(c,doc):
    c.saveState(); c.setFont('YH',8); c.setFillColor(GREY)
    c.drawString(20*mm,10*mm,'DELTASET Alpine STA – Prototype questions (draft) / 样品问题（草稿）')
    c.drawRightString(190*mm,10*mm,'Page %d'%doc.page); c.restoreState()
doc=BaseDocTemplate(OUT,pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=18*mm,bottomMargin=18*mm,title='DELTASET Alpine STA - Prototype questions',author='Anton')
doc.addPageTemplates([PageTemplate(id='p',frames=[Frame(20*mm,18*mm,170*mm,A4[1]-36*mm,id='f',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)],onPage=footer)])
doc.build(story)
import fitz
d=fitz.open(OUT); print(OUT,len(d),'pages')
for i,p in enumerate(d): print(i+1,p.get_text()[:70].replace('\n',' | '))
