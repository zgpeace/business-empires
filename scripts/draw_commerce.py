"""Rebuild the narrative atlas and the 20 ecosystem drawings. Uses the local
Natural Earth coastline in world.svg. Values and scope are in BOOK.md, notes 16-22."""
from draw_story_world import (add, text, box, circle, line, point, start, finish, dest,
                              bg, sea, ink, aqua, brass, wine, blue, sub, xy)
from xml.etree import ElementTree as ET
import json
coast=ET.parse(dest/'world.svg').find('.//*[@id="coast"]').attrib['d']
faint='#bed2d0'; fade='#d8e9e7'; gold='#efc789'; night='#102b39'; white='#ffffff'
mid='middle'
def txt(x,y,t,sz=28,c=ink,w=600): text(x,y,t,sz,c,w,mid)
def rule(y): line(f'M36 {y} H924',faint,2)
def arrow(p,c,x,y,u,v,w=5,r=15):
    line(p,c,w);point(x,y,u,v,c,r)
def coastmap(color='#a3c8c6',dy=0,water=sea):
    box(22,116+dy,916,390,water,16)
    for lat in (-45,-15,15,45,75):
        line(f'M35 {xy(0,lat)[1]+dy} H925',color,1.1,'4 9')
    add(f'<path d="{coast}" transform="translate(0,{dy})" fill="{color}"/>')
def badge(x,y,n,c=aqua):
    circle(x,y,21,c,white,2);txt(x,y+9,str(n),25,white,700)
def subhead(s): text(34,102,s,25,sub,500)
def chart():
    start('世界各地，做的是谁的生意？','2025年各区域出口去向与货物、服务全球总额。数字不是地区排名。',964)
    subhead('2025   /   从六个地区看买家，沿数字读到下方')
    coastmap('#37606a',12,night)
    for i,(x,y,lbl) in enumerate([(214,224,'北部美洲'),(334,395,'拉美与加勒比'),(505,209,'欧洲'),(530,354,'非洲'),(725,263,'亚洲'),(817,422,'大洋洲')],1):
        # Small rings identify places only. Distances carry no economic meaning.
        circle(x,y,29,'none','#a4c6ca',1.8)
        circle(x,y,21,gold);txt(x,y+9,str(i),26,night,700)
        text(x,y+61,lbl,27,white,600,mid)
    for i,(label,t) in enumerate([('北部美洲','约 73% 的货物出口卖到区外'),('拉美与加勒比','区外买家买走过半出口货物'),('欧洲','约 67% 的货物出口留在欧洲'),('非洲','发展中经济体最大买家是中国'),('亚洲','约 59% 的货物出口留在亚洲'),('大洋洲','约 95% 的货物出口卖到区外')],1):
        x=52+(i-1)%2*455;y=565+(i-1)//2*86
        badge(x,y-8,i);text(x+33,y,label,29,ink,700);text(x+33,y+36,t,25,sub,500)
    rule(802);text(32,857,'全球出口约 36 万亿美元',35,ink,700)
    text(920,854,'按现价美元计',24,sub,500,'end')
    box(36,880,888,60,brass,8);box(36,880,round(888*26.3/36),60,aqua,8)
    text(56,921,'货物  26.3 万亿',31,white,700);txt(804,920,'服务  9.7 万亿',28,white,700)
    finish('panorama.svg')
def flows():
    start('有些大买卖，只隔一道边界','2025年贸易记录的五条货物流向，以及全球货物贸易的三类组合。',968)
    subhead('2025   /   箭头从卖方指向买方，表示方向，金额单位为亿美元')
    coastmap(dy=15)
    for i,(p,q,t,b,c) in enumerate([((-104,22),(-99,37),(195,278),(169,284),aqua),((-106,56),(-96,40),(279,207),(308,194),aqua),((113,32),(-88,39),(480,66),(496,155),aqua),((18,1),(110,31),(665,389),(694,347),brass),((10,7),(53,24),(528,266),(540,274),brass)],1):
        x,y=xy(*p);y+=15;X,Y=xy(*q);Y+=15;u,v=t
        path=f'M{x},{y} Q{u},{v} {X},{Y}'
        line(path,white,9);arrow(path,c,X,Y,u,v,5,16);circle(x,y,6,c,white,2)
        badge(*b,i,c)
    for i,(t,val) in enumerate([('墨西哥 → 美国','5,390'),('加拿大 → 美国','3,920'),('中国 → 美国','3,270'),('非洲发展中经济体 → 中国','880'),('非洲发展中经济体 → 阿联酋','550')],1):
        y=572+52*((i-1)%3);x=43 if i<4 else 451; c=aqua if i<4 else brass
        badge(x+8,y-9,i,c);text(x+37,y,t,24,ink,600);text(x+(345 if i<4 else 468),y,val,28,c,700,'end')
    rule(709);text(35,764,'所有货物出口，谁和谁做买卖？',33,ink,700)
    x=36
    for label,v,c in [('发达经济体之间',9.8,blue),('两组之间',9.2,sub),('发展中经济体之间',6.9,aqua)]:
        w=888*v/25.9;box(x,804,w,48,c);txt(x+w/2,837,str(v)+' 万亿',26,white);txt(x+w/2,899,label,24,c);x+=w
    txt(480,948,'上面三项按美元计，排除了目的地不明等项目。',24,sub,500)
    finish('corridors.svg')
def routes():
    start('多出来的十天，在哪儿？','标出两条运河和绕过非洲的替代航线。2024年前两个月同比。',812)
    subhead('同样是从亚洲到欧洲，走红海还是绕过非洲南端？')
    coastmap('#b4d0cd',26)
    def track(coords,c):
        pts=[(round(xy(x,y)[0],1),round(xy(x,y)[1]+26,1)) for x,y in coords]
        d='M'+' L'.join(f'{x} {y}' for x,y in pts)
        line(d,white,9);line(d,c,5)
        for i in range(2,len(pts),4):point(*pts[i],*pts[i-1],c,17)
    track([(104,1),(98,6),(94,7),(80,5),(56,10),(44,12),(35,23),(32,31),(23,34),(12,37),(4,37),(-6,36),(-13,44),(-6,49),(4,52)],aqua)
    track([(104,1),(98,5),(78,-6),(54,-20),(49,-30),(29,-40),(16,-40),(7,-31),(3,-14),(-2,-3),(-16,1),(-24,17),(-22,30),(-16,43),(-6,49),(4,52)],brass)
    for x,y,tx,ty,label,c in [(-80,9,160,416,'巴拿马运河',blue),(32,30,652,241,'苏伊士运河',aqua),(18,-35,648,492,'好望角',brass)]:
        a,b=xy(x,y);b+=26
        line(f'M{a} {b} L{tx} {ty-12}',c,2.3);circle(a,b,8,c,white,2)
        text(tx,ty,label,27,c,700,mid,True)
    text(35,596,'2024 年头两个月，过河的货少了多少？',33,ink,700)
    for y,t,c,v,l in [(666,'苏伊士运河',aqua,50,'约少 50%'),(730,'巴拿马运河',blue,32,'约少 32%')]:
        text(38,y,t,30,c);box(226,y-26,500,26,fade,5);box(226,y-26,v*5,26,c,5);text(916,y,l,31,c,700,'end')
    text(36,791,'浅底代表上年同期运量，色条代表减少的部分。',24,sub,500)
    finish('seaways.svg')
def book():
    start('你买的这本书，谁来交货？','书和货款走相反的方向，支付、仓储、信息、电力在不同时间接力。公司为分工举例。',940)
    subhead('一次网上订书的假想行程   /   公司表示分工，数字是章号')
    for x,t in [(139,'印刷厂'),(480,'商店与仓库'),(820,'读者')]:
        if x==139:
            box(x-60,192,120,52,ink,7);box(x-40,154,80,47,aqua);box(x-37,223,74,39,white);line('M112 239h54m-54 12h42',ink,4)
        if x==480:
            line('M410 193l70 -43 70 43 M420 190v64h120v-64',ink,7)
            for X,Y in [(443,224),(482,224),(462,191)]:box(X,Y,33,27,aqua,3)
        if x==820:
            circle(x,173,22,ink);line('M755 210 Q820 201 820 222 Q820 201 885 210 v54 Q841 254 820 270 Q799 254 755 264 Z',aqua,6);line('M820 220V266',aqua,4)
        txt(x,317,t,31,ink,700)
    for x in [237,576]:
        arrow(f'M{x} 182 h138',aqua,x+140,182,x,182);arrow(f'M{x+138} 256 h-138',brass,x,256,x+138,256)
        txt(x+69,162,'书本',25,aqua);txt(x+69,237,'货款',25,brass)
    rule(359)
    for i,(q,h,answer,c) in enumerate([('货在哪里','备货与运输','06 沃尔玛管库存，04 福特让车更普及',aqua),('谁来收钱','跨行支付','07 Visa 让商户和买家各用自己的银行',brass),('谁送消息','通信网络','09 贝尔接通用户，10 康宁供应光纤',aqua),('谁记订单','计算服务','11 IBM 的电脑，15 亚马逊出租的算力',aqua),('谁造芯片','设备与制造','13 阿斯麦造光刻机，12 台积电造芯片',aqua),('谁让机器转','电力系统','03 西屋把电送到工厂和千家万户',aqua)]):
        y=425+88*i
        text(34,y,q,29,ink,700);text(233,y,h,26,c,600);text(399,y,answer,25,ink,500)
        if i<5:line(f'M35 {y+30}H925',faint,1.7)
    finish('system.svg')
def ledger():
    start('同一门生意，谁能说不？','1602年阿姆斯特丹三笔认股，1621年班达群岛种植者失去选择的自由。',665)
    subhead('荷兰东印度公司   /   认股簿中的三个人')
    for i,(k,n,v) in enumerate([('女佣','Dignum Jans','50'),('女佣的女儿','Grietgen Dirkx','60'),('大商人','Isaac le Maire','85,000')]):
        y=183+77*i;text(39,y,k,31);text(289,y,n,30,sub,500);text(900,y,v+' 荷兰盾',31,aqua,700,'end');rule(y+23)
    text(37,430,'1602   阿姆斯特丹',34,aqua,700);text(37,482,'在纸上签下自己愿意投的钱',28,ink)
    text(37,565,'1621   班达群岛',34,brass,700);text(37,618,'被奴役的人被迫种植、采摘肉豆蔻',28,ink)
    # An open nutmeg fruit with the reddish aril covering the seed.
    add('<g transform="translate(768 532) rotate(-24)">')
    line('M0 -68 Q27 -136 99 -126 Q60 -61 0 -68 M0 -68 L56 -107',aqua,6)
    add('<ellipse rx="83" ry="100" fill="#e7bb77"/><ellipse rx="66" ry="86" fill="#f6dfac"/><ellipse rx="43" ry="62" fill="#784127"/>')
    for i in (-28,-9,9,28):line(f'M{i} -52 q-23 37 2 57 t0 45','#e87838',8)
    add('</g>');finish('shares.svg')
if __name__=='__main__':
    chart();flows();routes();book();ledger()

# Twenty custom pictograms. Same frame, same reading order, different artifacts.
# Paths use the 100 x 100 local coordinate system in the roundel.
marks=[
 'M12 83H88 M14 18H85L54 10Z M49 20V80H31 M23 22V38 M11 38H35V72H11Z M74 22V55 M74 50A16 16 0 1 0 74 82A16 16 0 1 0 74 50 M74 66L82 54',
 'M50 11C43 30 23 48 23 61A27 27 0 0 0 77 61C77 47 56 24 50 11Z M36 61Q38 73 50 74',
 'M10 52H90 M12 52C25 -17 39 4 50 52S79 110 88 52 M50 12V88',
 'M14 60V45Q15 39 26 39L39 24H65L77 40L87 44V62H79 M40 62H61 M39 62A10 10 0 1 1 19 62A10 10 0 1 1 39 62 M81 62A10 10 0 1 1 61 62A10 10 0 1 1 81 62 M28 39H74 M51 25V39 M14 81H86',
 'M14 19H86 M26 19V43H60V19 M76 20V56 M70 61A6 6 0 1 0 82 61A6 6 0 1 0 70 61 M11 78H89 M20 86H28M44 86H52M68 86H76 M39 33H48',
 'M12 22H24L34 65H78L87 33H27 M35 46H82 M49 36V62M66 36V62 M39 79h2M72 79h2',
 'M15 24H85Q91 24 91 30V70Q91 76 85 76H15Q9 76 9 70V30Q9 24 15 24Z M11 40H89 M23 62H40 M65 62H76',
 'M14 46H70V79H14Z M70 54L89 44V80L70 70 M20 30A13 13 0 1 0 46 30A13 13 0 1 0 20 30 M48 30A13 13 0 1 0 74 30A13 13 0 1 0 48 30 M29 63H43',
 'M12 43V33Q12 14 50 14T88 33V43H70V33H30V43Z M41 33V44L16 69V81H84V69L59 44V33 M40 62A10 10 0 1 0 60 62A10 10 0 1 0 40 62',
 'M10 66C36 65 33 24 86 24 M10 74C45 74 46 34 86 34 M12 82C59 82 58 45 86 45 M76 13V15 M90 52L87 56',
 'M20 14H80V86H20Z M20 33H80M20 52H80 M31 24H52M31 43H52 M67 24h1M67 43h1 M32 73H54',
 'M42 86A37 37 0 1 1 58 86Z M17 36H83 M14 53H86 M20 70H80 M33 19V81 M50 15V84 M67 19V81',
 'M38 10H62V23H38Z M50 24V38 M22 41Q50 32 78 41Q50 53 22 41Z M26 43L47 71H53L74 43 M19 76H81V86H19Z',
 'M17 13H68V73H17Z M27 25H56 M27 35H56 M27 48H41V62H27Z M49 49H58M49 60H58 M70 29H82V87H32V75',
 'M23 64C4 63 4 34 26 34C28 6 71 4 73 34C97 35 96 64 76 64H23Z M32 74V84H68V74 M50 62V36M38 48L50 36L62 48',
 'M18 49Q7 22 37 22H58Q79 22 62 46L39 70Q22 91 17 66L15 54Q12 40 40 40H68Q96 40 81 67Q73 79 59 66L33 21 M69 72L80 85',
 'M14 19H86V69H45L26 84V69H14Z M33 44H34M49 44H50M65 44H66',
 'M35 14H65V26H35Z M40 26V34L28 44V83H72V44L60 34V26 M50 46V70M38 58H62',
 'M17 21H83V73H59L44 85V73H17Z M50 60C13 35 43 25 50 41C57 25 87 35 50 60Z',
 'M15 76V38H85V76Z M24 38V19H76V38 M26 52H47V66H26Z M62 53H75 M62 65H75 M22 81H78']
def impact(i,x):
    c=[aqua,blue,wine,'#205580','#0d6653'][(i-1)//4]
    desc=x['before']+'。'+x['act']+'。'+'。'.join('，'.join(x[k]) for k in 'abc')+'。'+x['cost']+'。'
    start(x['company']+'改变了谁的生意？',desc,645)
    text(919,58,f'产业关系   /   {i:02}',24,c,600,'end')
    rule(94)
    circle(139,233,88,c)
    add('<g transform="translate(76 170) scale(1.26)">');line(marks[i-1],white,4.5);add('</g>')
    text(269,160,'难题',26,sub);text(363,161,x['before'],31,ink)
    text(269,228,x['company'],36,c,700)
    text(269,284,x['act'],35,ink,700)
    line('M264 196V278',c,0)
    line('M481 313 V345 M166 383 V345 H794 V383 M481 345V383',c,4)
    for xx,k in zip([166,481,794],'abc'):
        point(xx,391,xx,344,c,16);who,what=x[k]
        txt(xx,445,who,33,c,700)
        txt(xx,497,what,min(28,291//len(what)),ink,550)
    rule(551);text(38,611,'另一面',28,brass,700);text(166,611,x['cost'],32,ink,600)
    finish(f'impact-{i}.svg')
if __name__=='__main__':
    data=json.loads((dest.parent/'ecosystems.json').read_text())
    assert len(data)==len(marks)==20
    for i,x in enumerate(data,1):impact(i,x)
