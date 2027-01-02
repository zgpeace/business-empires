"""Opening plates. Rebuild with Python 3 and the existing SVG, or pass Natural Earth
ne_110m_land.geojson as argv[1]. No web request is needed. See credits.md for provenance.
"""
from pathlib import Path
from math import pi,atan2,cos,sin
from html import escape
from xml.etree import ElementTree as ET
import json,sys
from apple_diagrams import FONT,VERSION
dest=Path(__file__).resolve().parents[1]/'history/civilization/book/narratives/plates'
sea='#e8f2f1';land='#a6c8c4';ink='#142e3b';aqua='#006570';brass='#aa421b';blue='#27499a';wine='#7a3459';sub='#385460';bg='#fcfaf6'
def add(v):a.append(v)
def text(x,y,label,sz=27,c=ink,b=600,anchor="start",halo=False):
    stroke='stroke="#fcfaf6" stroke-width="6" paint-order="stroke" stroke-linejoin="round"' if halo else ''
    add(f'<text x="{x}" y="{y}" font-size="{sz}" font-weight="{b}" fill="{c}" text-anchor="{anchor}" {stroke}>{escape(label)}</text>')
def box(x,y,w,h,c,r=0):add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
def circle(x,y,r,c,edge="none",width=0):add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{edge}" stroke-width="{width}"/>')
def line(p,c=ink,w=3,ds=''):add(f'<path d="{p}" stroke="{c}" stroke-width="{w}" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="{ds or "none"}"/>')
def point(x,y,u,v,c,r=17):
    angle=atan2(y-v,x-u)
    add(f'<path d="M{x:.1f},{y:.1f} l{-r*cos(angle-.5):.1f},{-r*sin(angle-.5):.1f} L{x-r*cos(angle+.5):.1f},{y-r*sin(angle+.5):.1f}Z" fill="{c}"/>')
def start(title,desc,h):
    global a
    a=[]
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="{h}" viewBox="0 0 960 {h}" role="img" font-family="{FONT}" data-visual-system="{VERSION}">')
    add(f'<title>{escape(title)}</title><desc>{escape(desc)}</desc>')
    box(0,0,960,h,bg)
    text(32,61,title,38,ink,700)
def finish(p):
    add('</svg>')
    raw='\n'.join(a)+'\n'
    ET.fromstring(raw)
    (dest/p).write_text(raw)
def xy(lon,lat):return (480+lon*2.53*(1-.19*(lat/90)**2),338-2.51*lat)
def coast():
    if len(sys.argv)==1:
        return ET.parse(dest/'world.svg').find('.//*[@id="coast"]').attrib['d']
    contours=[]
    for ft in json.loads(Path(sys.argv[1]).read_text())['features']:
        poly=ft['geometry']['coordinates'][0]
        if max(y for x,y in poly)<-58:continue
        pts=[tuple(round(a,1) for a in xy(x,y)) for x,y in poly]
        contours.append('M'+' '.join(f'{x:g},{y:g}' for x,y in pts)+'Z')
    return ''.join(contours)
def world():
    start('一张早餐桌，连着六大洲','巴西咖啡到美国，科特迪瓦可可到荷兰，澳大利亚小麦到印度尼西亚，中国制造的烤面包机在英国出售。路线仅表示贸易方向。',813)
    text(34,107,'四笔有记录的买卖　·　线条表示方向，不代表实际航路或交易量',24,sub,500)
    box(22,128,916,370,sea,14)
    for lat in [-45,-15,15,45,75]:
        line('M30 '+str(xy(0,lat)[1])+' H930','#d0e4df',1.5,'3 7')
    add(f'<path id="coast" d="{coast()}" fill="{land}"/>')
    for i,(p,q,control,color,label,source,end,name) in enumerate([
        ((-48,-20),(-94,38),(235,367),aqua,(205,347),'巴西','美国','咖啡'),
        ((-5,7),(5,52),(420,230),brass,(399,302),'科特迪瓦','荷兰','可可'),
        ((131,-29),(111,-6),(807,352),blue,(839,355),'澳大利亚','印度尼西亚','小麦'),
        ((114,30),(-2,54),(625,126),wine,(650,156),'中国','英国','烤面包机')],1):
        x,y=xy(*p);X,Y=xy(*q);u,v=control
        line(f'M{x},{y} Q{u},{v} {X},{Y}',color,4.8)
        circle(x,y,7,color,'white',2.3);point(X,Y,u,v,color,20)
        X,Y=label;circle(X,Y,18,color,bg,2);text(X,Y+8,str(i),23,'white',700,'middle')
        H=556+59*((i-1)//2);xx=44+454*((i-1)%2)
        circle(xx,H-10,18,color);text(xx,H-2,str(i),23,'white',700,'middle')
        text(xx+30,H,name,26,color,700)
        text(xx+(148 if i==4 else 106),H,source+' → '+end,26,ink,600)
    line('M33 644 H927','#bcd0ce',2)
    text(36,693,'2024 年全球跨境贸易，合计约 33 万亿美元',30,ink,700)
    box(36,715,888,58,brass,6);box(36,715,673,58,aqua,6)
    text(58,754,'货物约 25 万亿',28,'white',700)
    text(817,754,'服务约 8 万亿',26,'white',700,'middle')
    finish('world.svg')
def bakery():
    start('面包店卖完了最后一只面包','上游农场供货给面粉厂，面粉送到面包店，面包卖给顾客。货款反向支付，订单提前通知备货。',665)
    text(34,110,'卖得越快，有时越缺钱。先看店主得在哪一天掏钱。',27,sub,500)
    # Four details of the same bakery. Silhouettes are drawn at reading size.
    for x in (87,117,147):
        line(f'M{x} 270 v-85',aqua,4)
        for k in range(4):
            y=196+20*k
            for dx in (-10,10):line(f'M{x+dx} {y-14} l{-dx} 12','#ac762a',7)
    for x in [295,339]:
        box(x,189,40,76,sub,3);line(f'M{x} 181 l20 -18 20 18',ink,5)
    box(380,211,40,54,brass);line('M292 268 H426',ink,5)
    box(531,181,128,88,ink,6);box(542,211,106,47,'#eed5b2',3)
    for x in [549,570,591]:circle(x,197,4,bg)
    line('M552 248 Q568 201 584 248 Q609 206 635 248 Z',brass,5)
    circle(837,194,24,brass)
    line('M785 265 Q837 180 889 265 Z',aqua,9)
    for x,k in zip((117,357,595,837),('麦农','面粉厂','面包店','顾客')):text(x,314,k,30,ink,700,'middle')
    for x,k in zip([117,357,595],['小麦','面粉','面包']):
        line(f'M{x} 367 h215',aqua,5);point(x+222,367,x,367,aqua)
        text(x+110,355,k,25,aqua,600,'middle')
        line(f'M{x+222} 428 h-215',brass,5);point(x,428,x+200,428,brass)
        text(x+110,416,'付款',25,brass,600,'middle')
    line('M837 453 V488 H117 V456',sub,3,'7 8');point(117,452,117,490,sub)
    box(269,464,423,50,bg)
    text(480,496,'明天要多少？订单先往回走',27,sub,600,'middle')
    line('M35 537 H925','#bcd0ce',2)
    text(36,583,'周一买粉　→　周二送货　→　月底学校才结账',30,ink,700)
    text(36,633,'中间的日子，店主得有积蓄，或找到肯赊账、肯贷款的人。',26,sub,500)
    finish('bakery.svg')
def chip():
    start('要买的机器还没造好，谁肯先付钱？','蔡司提供光学系统，阿斯麦制造光刻机，台积电承接英伟达的芯片设计。台积电也为阿斯麦的研发出资。',715)
    text(33,112,'顺着蓝线看分工，再沿橙线往回走。',27,sub,500)
    def plant(x,city,company,feature):
        text(x,253,city,25,sub,500,'middle')
        text(x,299,company,35,ink,700,'middle')
        text(x,342,feature,25,aqua,600,'middle')
    plant(112,'德国','蔡司','做光学系统')
    plant(354,'荷兰','阿斯麦','造光刻机')
    plant(602,'新竹','台积电','制造芯片')
    plant(840,'美国','英伟达','设计芯片')
    line('M61 168 Q110 214 162 168',aqua,12)
    line('M83 147 L110 188 L143 139',brass,3)
    box(301,153,106,53,aqua,4);box(318,138,70,28,sub,2)
    box(322,177,37,14,bg);circle(387,184,8,bg)
    circle(602,176,41,aqua)
    for i in range(-1,2):
        off=i*20
        line(f'M{570 if i else 562} {176+off} H{634 if i else 642}',bg,2)
        line(f'M{602+off} {145 if i else 136} V{207 if i else 216}',bg,2)
    box(802,142,76,68,aqua,5);box(818,155,43,42,bg)
    for i in range(4):line('M791 '+str(154+i*14)+' h98',aqua,4)
    for x,X in [(183,275),(427,525)]:
        line(f'M{x} 175 H{X}',aqua,5);point(X,175,x,175,aqua)
    for y,x,X in [(157,780,660),(201,660,780)]:
        line(f'M{x} {y} H{X}',aqua,4);point(X,y,x,y,aqua)
    text(717,186,'图纸与芯片',20,aqua,600,'middle')
    line('M602 370 V423 H354 V373',brass,5);point(354,366,354,423,brass)
    text(478,472,'2012 年，台积电答应拿出两笔钱',30,brass,700,'middle')
    line('M50 506 H910','#bdcecd',2)
    for x,v,txt in [(250,'8.38 亿欧元','购买阿斯麦股份'),(700,'2.76 亿欧元','分五年支持多项研发')]:
        text(x,565,v,36,ink,700,'middle');text(x,611,txt,26,sub,500,'middle')
    text(480,680,'机器早一天做好，买家也能早一天把新本领卖给客户。',27,ink,600,'middle')
    finish('partners.svg')
if __name__=="__main__":
    world()
    bakery()
    chip()
