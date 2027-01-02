"""Recreate the 20 original explanatory plates in BOOK.md. All measurements are in SVG user units.
Numbers and historical qualifications are sourced in the matching chapter's endnotes.
"""
from pathlib import Path
from html import escape
from math import sin,cos,pi,exp
from xml.etree import ElementTree
from apple_diagrams import VERSION, FONT
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'history/civilization/book/narratives/plates'
OUT.mkdir(parents=True,exist_ok=True)
# A dark ink, two high-contrast spot inks and translucent washes on warm paper.
I='#162d39';M='#425a68';B='#006e77';C='#a0401d';G='#a56a26'
P='#f9f8f4';U='#d8eeeb';R='#f7e1cf';L='#c7d2d0';W='#ffffff'
def emit(v): a.append(v)
def rect(x,y,w,h,f,r=0,s='none',sw=2):
    emit(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
def dot(x,y,r,f,s='none',sw=2):
    emit(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>')
def d(path,c=I,w=3,f='none',dash=''):
    emit(f'<path d="{path}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" fill="{f}" '+(f'stroke-dasharray="{dash}"' if dash else '')+'/>')
def line(x,y,X,Y,c=L,w=2,dash=''):d(f'M{x},{y} L{X},{Y}',c,w,'none',dash)
def t(x,y,txt,size=29,col=I,weight=500,align='middle'):
    emit(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{col}" text-anchor="{align}">{escape(str(txt))}</text>')
def l(x,y,txt,size=29,col=I,weight=500): t(x,y,txt,size,col,weight,'start')
def arrow(x,y,X,Y,c=I,w=4):
    import math
    angle=math.degrees(math.atan2(Y-y,X-x))
    line(x,y,X,Y,c,w)
    emit(f'<path transform="translate({X} {Y}) rotate({angle})" d="M-16 -9 L2 0 L-16 9 Z" fill="{c}"/>')
def group(x,y,k=1,r=0):emit(f'<g transform="translate({x} {y}) rotate({r}) scale({k})">')
def end():emit('</g>')
def start(n,question,desc):
    global a,num
    a=[];num=n
    emit(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="640" viewBox="0 0 900 640" data-visual-system="{VERSION}" role="img" font-family="{FONT}">')
    emit(f'<title>{escape(question)}</title><desc>{escape(desc)}</desc>')
    rect(0,0,900,640,P)
    l(39,68,question,40,I,700);t(855,66,f'{n:02d}',29,G,700,'end')
    line(40,99,860,99);line(40,99,107,99,C,5)
def finish(text):
    line(40,553,860,553)
    t(450,608,text,29,I,600)
    emit('</svg>')
    source='\n'.join(a)+'\n'
    ElementTree.fromstring(source)
    (OUT/f'{num:02}.svg').write_text(source)
def paper(x,y,k=1,c=M):
    group(x,y,k);d('M-52 -65 H23 L52 -36 V65 H-52 Z',c,3,W)
    d('M23 -65 V-36 H52',c,3)
    for i in range(4): line(-33,-16+18*i,34 if i!=3 else 11,-16+18*i,c,4)
    end()
def wheel(x,y,r):
    dot(x,y,r,I);dot(x,y,.69*r,P)
    for i in range(10):
        ang=pi*i/5;line(x,y,x+cos(ang)*.72*r,y+sin(ang)*.72*r,G,2)
    dot(x,y,.2*r,I)
def car(x,y,k=1):
    group(x,y,k)
    for j in (-73,74):wheel(j,0,29)
    d('M-91 -32 L-80 -64 H19 L37 -49 H89 V-15 H-57 Z',I,3,B)
    d('M-78 -61 L-85 -104 H8 L20 -58 M-29 -61 V-103 M-95 -106 H17 M-96 -22 H89',I,6)
    d('M-109 -20 Q-71 -58 -40 -16 H39 Q71 -56 109 -20',I,6)
    dot(94,-46,8,G);end()

start(1,'煤究竟花在哪儿了？','左边在汽缸里喷水，汽缸也跟着变冷。右边蒸汽另走一条管，在缸外变回水。')
for x,c in [(217,B),(605,C)]:
    group(x,0)
    rect(-82,235,164,205,U if c==B else R,0,c,7)
    for i in range(-2,3):
        line(i*31,449,i*31,465,c,5)
    rect(-9,180,18,101,M)
    rect(-79,273,158,19,I,4)
    arrow(34,196,34,256,M,4)
    if c==B:
        d('M-145 367 H-98 L-61 343',B,10)
        for j in range(4):
            d(f'M-60 342 Q-10 {293+j*20} 50 {313+j*33}',B,3,'none','5 9')
    else:
        for k in (-34,0,34):d(f'M{k} 408 q-22 -24 0 -44 t0 -42',C,5)
    end()
t(217,157,'旧机器',33,I,700);t(644,157,'瓦特的改动',33,I,700)
line(415,162,415,509)
d('M682 401 H731 V286 H797 V343',M,17)
d('M682 401 H731 V286 H797 V343',P,10)
arrow(747,286,790,286,C)
rect(751,342,95,103,U,9,B,5)
for i in range(3):d(f'M760 {395+i*14} q9 -7 19 0 t19 0 t19 0 t19 0',B,3)
t(795,249,'冷凝器',26,B,700)
t(217,511,'喷水后，缸也凉了',30,B,600)
t(602,511,'缸壁热',29,C,700);t(794,511,'蒸汽冷却',28,B,700)
finish('把冷却挪到旁边，下次进汽，就少烧一份暖缸的煤。')

start(2,'谁运的油，谁收的退款？','南方改进公司合同中的两种托运人。铁路向圈外油商收取全价，退款却归南方改进公司。')
for y,who,color in [(221,'圈内油商',B),(435,'圈外油商',C)]:
    group(110,y)
    rect(-38,-55,76,100,I,12);rect(-33,-50,66,90,color,9)
    for j in [-30,16]:rect(-45,j,90,8,G,3)
    end()
    t(110,y+83,who,27,I,700)
    arrow(182,y,383,y,color,6); t(284,y-23,'$2.56',38,color,700)
for y in (221,435):
    arrow(525,y,690,y,B,6);t(605,y-23,'$1.06',38,B,700)
    t(604,y+44,'返给',26,M)
rect(396,153,116,335,'#e5e9e7',9)
for j in range(13):line(419,170+j*25,489,170+j*25,'#c3ccc9',6)
line(431,155,431,486,I,5);line(478,155,478,486,I,5)
t(455,531,'铁路',26)
rect(704,151,153,341,U,6)
for y in (172,466):line(716,y,846,y,B,3)
t(780,300,'南方改进',29,B,700);t(780,343,'公司',29,B,700)
t(280,264,'每桶运费',26,M);t(280,478,'每桶运费',26,M)
finish('圈外人发一桶，圈内也能拿钱。这份合同遭抗议后未实行。')

start(3,'瀑布的电，怎么开动电车？','1896年，交流电在尼亚加拉升压，送到布法罗降压，再变成电车能用的直流电。')
for i in range(10):
    d(f'M40 {235+i*9} H{107-i*6} Q{186-i*6} {228+i*9} {186-i*6} 396 V460',B,5)
for i in range(8):dot(65+i*20,456+8*sin(i),17,U)
d('M44 476 H846',I,4)
for x in [261,467,622]:
    d(f'M{x-30} 458 L{x} 223 L{x+30} 458 M{x-28} 433 L{x+18} 371 L{x-12} 318 L{x+8} 277 M{x-39} 252 H{x+39}',M,4)
d('M145 375 Q183 301 261 252 Q361 317 467 252 Q534 311 622 252 L700 338',C,5)
t(364,153,'11,000 伏',40,C,700);t(364,197,'沿途高压输送',26,M)
t(123,157,'2,200 伏',34,B,700);t(121,199,'发电',26,M)
t(636,161,'370 伏',34,I,700);t(636,201,'降压',26,M)
rect(690,340,153,98,C,10,I,3);rect(681,333,173,12,I,4)
for j in range(4):rect(703+34*j,353,26,42,P,2)
for j in (716,814):wheel(j,457,17)
line(726,331,801,271,I,4)
line(730,271,856,271,I,3)
t(783,231,'550 伏',33,C,700)
t(132,520,'尼亚加拉',28,B,700);t(657,520,'布法罗 · 变流后接上电车线',27,I,700)
finish('一路送的是交流电，最后接上车顶的，仍是直流电。')

start(4,'T 型车，降价途中也涨价','同一款敞篷旅行版，不同销售年份的标价。每枚价签独立显示，年份间距不代表时间间隔。')
car(743,240,.87)
for y in (0,500,1000):
    yy=467-y*.305;line(115,yy,855,yy,L,2,'6 8' if y else '')
    t(94,yy+9,str(y),24,M,500,'end')
vals=[850,950,780,690,600,360,525,290]
years=['1908','1909','1910','1911','1912','1916','1918','1925']
for j,v in enumerate(vals):
    x=158+94*j;h=v*.305;y=467-h
    rect(x-29,y,58,h,C if j in (1,6) else B,4)
    t(x,y-15,v,32,C if j in (1,6) else I,700);t(x,510,years[j],24,M)
l(42,135,'美元',22,M)
finish('旅行版美元标价。前七项按销售年度起始年列示。')

start(5,'要修这颗螺栓，先得拆掉什么？','左边在螺栓仍露在外面时修好。右边等装完再修，已装好的覆盖件就得拆下来。')
def bolt(x,y):
    group(x,y,1,-13)
    rect(-17,-65,34,101,M,3,I)
    for i in range(7):line(-16,-38+10*i,16,-44+10*i,P,3)
    d('M-39 -96 H39 V-58 H-39 Z',I,3,C);line(-12,-80,12,-80,W,4)
    end()
for x in (226,667):
    group(x,0)
    d('M-150 371 L19 317 L150 369 L-19 429 Z',I,3,'#a0b9bb')
    d('M-150 371 L-19 429 L150 369 V411 L-19 470 L-150 410 Z',I,3,M)
    bolt(0,365)
    end()
t(226,164,'立刻叫人来帮忙',30,B,700);t(668,164,'让它接着往前走',30,C,700)
line(450,161,450,502)
d('M62 209 H372',G,5);d('M217 210 V237',G,5);dot(217,244,10,G)
for y,f in [(272,U),(203,R)]:
    group(667,y)
    d('M-150 21 L19 -27 L150 21 L-19 72 Z',I,3,f)
    d('M-150 21 L-19 72 L150 21 V33 L-19 84 L-150 33 Z',I,3,L)
    end()
arrow(842,370,842,220,C,4)
t(225,514,'螺孔还露在外面',27,I)
t(667,514,'得先拆内饰，再修螺孔',27,I)
finish('停下来耽误眼前这一步，拖到最后，可能得把几步重做。')

start(6,'山姆把价签改了，少赚了多少？','按每十二条进货价两美元计算，打包数就是卖完一打能收到的美元数。')
for y,n in [(240,3),(426,4)]:
    c=B if n==3 else C
    l(38,y-42,'$1',44,c,700);l(38,y+9,f'买 {n} 条',29,I,600)
    for j in range(12):
        x=169+j*39
        rect(x,y-53,32,49,c,3)
        line(x+4,y-45,x+28,y-45,W,3)
        line(x+7,y-13,x+19,y-13,W,3)
        if j%n==0:
            d(f'M{x} {y+9} v9 h{39*n-7} v-9',I,2.5)
            t(x+(39*n-7)/2,y+53,'$1',27,c,700)
    t(749,y-26,f'收 {12//n} 美元',31,I,600)
    t(749,y+21,f'毛利 {12//n-2} 美元',30,c,700)
t(396,149,'同样十二条，进价两美元',28,M)
line(40,327,860,327)
finish('新价卖两打，才抵得上原价卖一打的毛利。')

start(7,'为什么药店肯让出六美分？','按每美元分成一百份。交给银行的六美分，换走店家自己追账的麻烦。')
for j in range(100):
    row,col=divmod(j,10); dot(72+col*39,152+row*39,15,C if j>=94 else B)
d('M220 517 v9 h218 v-9',C,3)
line(463,145,463,517)
t(660,183,'一笔一美元的生意',30,M)
l(505,283,'94',74,B,700);l(610,276,'美分归商户',32,I,600)
l(505,326,'还得扣掉进货等成本',27,M)
l(509,424,'6',74,C,700);l(580,416,'美分给银行',32,I,600)
l(505,465,'寄账单、等还款，银行接手',26,M)
finish('原先省下的手续费，也要拿去付记账、催账的开销。')

start(8,'银行家看到的，究竟是哪一版？','用一只汤碗示意同一个镜头如何推进。片方可能在任何一步剪掉它。')
for j in range(3):
    x=168+j*282;c=[M,B,C][j]
    group(x,300)
    rect(-132,-106,264,211,I,5)
    for i in range(9):
        for h in [-97,85]:rect(-117+27*i,h,15,11,P,2)
    rect(-122,-67,244,136,P if j!=2 else '#e4bf83')
    if j==2:
        for i in range(5):line(-118,-17+i*19,120,-17+i*19,G,2)
        rect(-122,-67,244,57,U)
    if not j:
        d('M-83 -9 L35 55 M12 -46 L55 -5 M-63 50 L59 20 M-96 5 H94 M-10 -40 V60',L,2)
    d('M-72 -3 Q-49 69 0 46 Q49 69 72 -3 Z',c,4,W if j!=2 else B)
    rect(-30,44,60,9,c,2)
    emit(f'<ellipse cx="0" cy="-4" rx="72" ry="13" fill="{R if j==2 else P}" stroke="{c}" stroke-width="3"/>')
    d('M12 -2 L72 -51',c,7)
    for h in (-40,-15):d(f'M{h} -24 q-10 -7 0 -17 t0 -17',c,2.5)
    end()
    t(x,467,['铅笔试画','描出轮廓','配上颜色和背景'][j],29,I,700)
t(450,145,'以一碗汤为例，示意画师怎样完成镜头',27,M)
finish('有些段落已着色，有些还只有草稿。喝汤的戏最后被剪掉了。')

start(9,'六户人家，得拉几条线？','每两户单独拉线需要十五条。若每户都接到同一交换台，只需六条用户线。')
for x in (233,665):
    pos=[(x+148*cos(j*pi/3),313+145*sin(j*pi/3)) for j in range(6)]
    for j,(a1,b1) in enumerate(pos):
        if x<450:
            for a2,b2 in pos[j+1:]:line(a1,b1,a2,b2,M,3)
        else:line(a1,b1,x,313,B,5)
    for j,(a1,b1) in enumerate(pos):
        group(a1,b1,.9)
        d('M-30 -3 L0 -31 L30 -3 V29 H-30 Z',I,3,P)
        rect(-8,0,16,28,C);end()
    if x>450:
        dot(x,313,58,B);t(x,322,'交换台',28,W,700)
line(449,145,449,504)
t(232,514,'户户直连 · 15 条',31,I,700)
t(666,514,'接入交换台 · 6 条',30,B,700)
finish('要找谁，接线员临时替你接通。图中只算用户线路。')

start(10,'灯明明亮着，怎么读错了？','两次闪光向前传播。走不同路径，先后到达的光把两次闪光之间的间隙抹掉。')
def pulse(x,y,s,c):
    line(x-83,y,x+83,y,M,2)
    pts=[(x+i,y-105*(exp(-((i-31)/s)**2)+exp(-((i+31)/s)**2))) for i in range(-83,84,2)]
    d('M'+' L'.join(f'{u} {v:.1f}' for u,v in pts),c,5)
for y,m in [(276,True),(497,False)]:
    c=C if m else B
    pulse(137,y,9,B)
    rect(265,y-107,340,103,U,10)
    if m:
        d(f'M270 {y-50} l55 -49 l55 89 l55 -89 l55 89 l55 -89 l55 49',C,4)
    arrow(268,y-50,601,y-50,B,4)
    pulse(752,y,38 if m else 13,c)
    t(434,y-128,'多模 · 路径有长有短' if m else '单模 · 少一种干扰',28,I,700)
    t(751,y+39,'间隙模糊' if m else '仍能分开',28,c,700)
    t(138,y+39,'闪两下',27,I)
line(40,331,860,331)
finish('间隙一旦消失，接收端就很难数清亮了几次。')

start(11,'周五发工资，周四敢换电脑吗？','用旧工资程序说明过渡。某些新机型可以模拟旧机，让旧程序先照常工作，再安排改写。')
def cabinet(x,y,k=1,c=B):
    group(x,y,k)
    rect(-82,-99,164,191,W,4,I,4)
    rect(-79,-95,158,54,c)
    for j in range(9):dot(-61+(j%9)*15,-71,4,W)
    for j in (-37,37):
        dot(j,5,31,M);dot(j,5,13,P);dot(j,5,5,I)
    rect(-71,49,142,28,c,4)
    for j in (-72,52):rect(j,92,20,10,I)
    end()
paper(95,317,.81)
t(106,444,'旧工资程序',26,I,700)
arrow(156,321,268,321,M,4)
cabinet(384,317,1.1)
t(385,162,'新机 360/30',32,I,700)
t(380,478,'选配模拟功能',29,B,700)
d('M474 311 H568 V201 H652 M568 310 V450 H652',I,3)
dot(568,311,9,I)
paper(757,209,.69,B);paper(757,445,.69,C)
t(748,308,'先照旧发薪',27,B,700);t(748,535,'再换新程序',27,C,700)
finish('工程师替客户争取的，是两次改动之间的一段时间。')

start(12,'公司小，能不能有自己的芯片？','几家设计公司分别交付设计，向同一家工厂订购制造服务。不同订单由同一座工厂承接。')
for j in range(3):
    y=179+150*j
    rect(50,y-54,118,109,P,7,I,3)
    for i in range(3):
        d(f'M{68+i*24} {y-40} v{20+j*8} h{18-j*5} v{58-j*8}',[C,B,G][j],5)
    l(194,y+10,['设计甲','设计乙','设计丙'][j],29,I,600)
    d(f'M310 {y} H342 L404 330',M,3)
d('M398 413 V285 L456 246 V285 L522 246 V285 H552 V180 H590 V413 Z',I,4,U)
for i in range(4):rect(417+39*i,318,25,39,B)
t(496,464,'同一家代工厂',29,B,700)
arrow(608,330,672,330,I)
dot(762,330,83,I)
for i in range(-3,4):
    for j in range(-3,4):
        if i*i+j*j<=10:rect(754+20*i,322+20*j,16,16,[U,R,W][(i+2*j)%3],2)
t(755,464,'按订单交货',27,I,700)
finish('设计公司把钱花在设计上，工厂汇集订单来养昂贵的设备。')

start(13,'这盏灯，一秒要点亮多少次？','锡滴被两束先后到达的激光击中。图为光源原理示意，微观过程不按比例绘制。')
for j,x in enumerate([155,449,741]):
    if j<2:arrow(x+85,310,x+187,310,L,5)
    if j:
        d(f'M{x-97} 145 L{x+4} 302 L{x-74} 145 Z',C,2,R)
        t(x+15,157,['','第一束','第二束'][j],25,C,700)
    if j==0:
        dot(x,310,39,M);dot(x-12,297,10,W)
        dot(x,202,13,L);dot(x,155,7,L)
    if j==1:
        emit(f'<ellipse cx="{x}" cy="310" rx="76" ry="19" fill="{I}"/>')
    if j==2:
        for i in range(27):
            th=2*pi*i/27
            line(x+50*cos(th),310+50*sin(th),x+100*cos(th),310+100*sin(th),B if i%2 else G,4)
        dot(x,310,55,R);dot(x,310,36,C);dot(x,310,22,W)
    t(x,472,['一滴熔化的锡','先打扁','再打到发光'][j],30,I,700)
t(450,527,'每秒约 50,000 滴，每滴两次',29,C,700)
finish('发出的极紫外光还得经过镜子，才能到达晶圆。')

start(14,'如果只问顾客两个问题','买电脑给谁用，摆在桌上还是随身带走。用四种轮廓表示产品方向，不是四款同步上市的机器。')
line(520,129,520,518);line(43,349,853,349)
t(341,151,'摆在桌上',30,M,700);t(699,151,'带着走',30,M,700)
for j in range(2):
    y=242+187*j;c=[B,C][j]
    t(113,y+7,['家用','专业'][j],34,c,700)
    if j==0:
        d('M272 280 Q231 190 325 185 H367 Q437 208 404 280 Z',I,3,c)
        rect(277,188,117,94,P,18,I)
        rect(288,196,96,71,I,10)
    else:
        rect(260,375,127,100,I,7);rect(269,384,109,77,R,4)
        rect(395,370,42,122,c,6);rect(405,385,23,6,W)
        line(326,475,326,485,I,8);line(290,485,359,485,I,7)
    t(341,y+92,['iMac','专业台式机'][j],26,I,600)
    rect(635,y-52,128,90,c,8,I,3)
    rect(646,y-40,106,65,W,4)
    d(f'M635 {y+38} h128 l22 18 H613 Z',I,3,c)
    t(699,y+92,['家用笔记本','专业笔记本'][j],26,I,600)
finish('这张表留出了家用台式机的位置，却容不下牛顿掌上电脑。')

start(15,'顾客存了 500 GB，唐得买多少硬盘？','一格代表一百GB。早期两套独立设备加预留空间共需约一千四百GB。')
for j in range(14):
    x=63+j*56;col=B if j<5 else (C if j<10 else M)
    rect(x,226,48,121,col,5)
    dot(x+24,258,15,P);dot(x+24,258,6,col)
    line(x+12,307,x+35,307,P,3)
    line(x+12,321,x+35,321,P,3)
    dot(x+23,287,3,P)
for x,n,col,txt in [(64,5,B,'第一份'),(344,5,C,'第二份'),(624,4,M,'多留的容量')]:
    w=n*56-12
    d(f'M{x} 363 v14 h{w} v-14',col,4)
    t(x+w/2,423,txt,30,col,700)
    t(x+w/2,479,('约 ' if n==4 else '')+str(n*100)+' GB',35,I,700)
t(450,177,'唐的旧账本  /  合计约 1,400 GB',33,I,700)
finish('预留约 400 GB 是按总数倒推。每格代表 100 GB。')

start(16,'两张网页，都收到两条链接','上游网页的重要性不同，链接数量相同并不意味着权重相同。这里只演示一个信号，不模拟谷歌完整排名。')
for j,x in enumerate([256,653]):
    c=B if j==0 else M
    for tx in [x-86,x+86]:
        arrow(tx,298,x+int((tx-x)*.36),386,c,4)
    paper(x-86,253,.58,c);paper(x+86,253,.58,c)
    paper(x,430,.69,c)
    t(x,521,'网页甲' if not j else '网页乙',28,c,700)
for j in range(4):
    dot(58+70*j,147,11,G)
    arrow(58+70*j,165,153+11*j,209,G,3)
l(360,164,'还有其他网页给它指路',27,G,700)
line(324,155,289,155,G,3)
line(449,226,449,499)
finish('光数有几条链接还不够。是谁把读者领来的？')

start(17,'判决读到一半，原告换人了','马塔案中提交的虚假判决，原告身份前后不同，没有写完结论，案号却来自另一场真实诉讼。')
d('M74 148 H397 L446 198 V488 L413 480 L383 505 L343 482 L298 499 L256 480 L213 497 L166 483 L123 501 L74 491 Z',M,3,W)
d('M397 149 V198 H445',M,3)
for y in [186,212,240,270,295,345,376,409,441,470]:
    line(105,y,338 if y in [186,376,441] else 403,y,L,6)
for y,c,x,txt in [(239,C,285,'开头 · 亲人身故索赔'),(345,B,196,'中段 · 另一旅客遭拒载'),(480,C,336,'结尾 · 没有判决结论')]:
    line(x,y,426,y,c,5);dot(x,y,7,c)
    d(f'M436 {y} H470 L500 {y-15}',c,2)
    l(511,y-8,txt,28,I,600)
t(642,157,'疑点藏在纸上',30,M,700)
finish('案号确有其号，却属于别的案子。图为疑点示意。')

start(18,'一瓶药，先得走过多少扇门？','1943年一次求药经过与1945年春普通供应的对照。每个圆点表示这两个故事中接手求助的人或单位。')
l(45,161,'1943 年',33,C,700);l(237,160,'马隆一家找青霉素',31,I,600)
def route(y,xs,names,col):
    for x,X in zip(xs,xs[1:]):arrow(x+30,y,X-30,y,col,4)
    for j,(x,name) in enumerate(zip(xs,names)):
        dot(x,y,23,col);dot(x,y,9,W);t(x,y+70,name,28,I,600)
route(230,[95,298,550,789],['父亲','报社','战时生产委员会','医院'],C)
line(40,336,860,336)
l(45,397,'1945 年',33,B,700);l(237,396,'美国开放普通药品供应渠道',31,I,600)
route(462,[95,373,789],['病人','医生开处方','药房'],B)
finish('药走进普通人的生活，还得等普通药房也能拿到货。')

start(19,'两个数字，能讲完她的一生吗？','四百六十九人试验的两组至疾病进展中位时间。不能拿两组的中位数之差预测个人寿命。')
l(44,162,'469 人随机试验 · 至疾病进展的中位时间',32,M,600)
for j in range(9):
    x=232+75*j;line(x,210,x,442,L,2,'4 7');t(x,485,str(j),25,M)
for j,y in enumerate([255,373]):
    c=B if j else M
    l(45,y+10,['单用化疗','加用新药'][j],30,I,600)
    v=[4.6,7.4][j]
    line(232,y,232+v*75,y,c,9);dot(232+v*75,y,14,c)
    t(232+v*75,y-29,str(v)+' 个月',29,c,700)
line(232,443,832,443,I)
t(535,528,'从入组算起（月）',25,M)
finish('这两个中位数之差，不能用来推算某一个人能多活多久。')

start(20,'同一笔收购，钱进了谁的口袋？','以股换股时股东收到对方股票。另行购买新发行股份才给公司带来现金。')
for j,(x,y) in enumerate([(98,239),(98,447)]):
    for u in [-8,0,8]:paper(x+u,y+u,.68,[C,B][j])
    l(192,y-16,['先买新发行的股份','随后完成换股合并'][j],30,I,700)
    l(192,y+33,['约 5,000 万美元现金','支付因美纳股票'][j],28,[C,B][j],600)
    arrow(499,y,622,y,[C,B][j],5)
l(43,145,'2006 年 11 月',26,C,700);line(42,337,853,337)
l(43,380,'2007 年初',26,B,700)
rect(665,169,117,88,U,2,I,4)
for i in range(4):
    for k in range(3):rect(677+i*25,179+k*23,15,13,I)
t(721,305,'Solexa 公司',29,C,700)
for i in [679,721,763]:
    dot(i,416,16,B);rect(i-16,438,32,33,B,7)
t(720,521,'Solexa 股东',29,B,700)
finish('股东愿意换股，公司的工资仍得照发。两笔交易各有用处。')
