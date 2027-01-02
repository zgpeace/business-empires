#!/usr/bin/env python3
"""Original wide editorial product plates, designed at the print book's B5 width.
The objects are explanatory diagrams, not product photos or exact engineering drawings.
Each plate has a distinct mechanism and evidence qualification; no external runtime.
"""
from pathlib import Path
from html import escape as esc
from math import sin,cos,pi
import json
from apple_diagrams import VERSION, FONT
ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'history/civilization/book/wide-products'
BLUE='#0066cc'; TEAL='#087f83'; NAVY='#1d1d1f'; SLATE='#515154'; MUTED='#6e6e73'; LIGHT='#eaf3ff'; GREEN='#e5f5f0'; GREY='#e8e8ed'; PAPER='#f5f5f7'; WHITE='#ffffff'; RED='#b94248'; ORANGE='#a35c18'
W,H=1200,430
def rect(x,y,w,h,fill=WHITE,stroke='none',rx=12,sw=3):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def path(d,stroke=NAVY,fill='none',sw=4,arrow=None,dash=None):
 return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"'+(f' marker-end="url(#{arrow})"' if arrow else '')+(f' stroke-dasharray="{dash}"' if dash else '')+'/>'
def line(x,y,X,Y,c=SLATE,sw=4,arrow=None,dash=None):return path(f'M{x},{y} L{X},{Y}',c,'none',sw,arrow,dash)
def circle(x,y,r,fill=WHITE,stroke='none',sw=3):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def txt(x,y,s,sz=30,c=NAVY,weight=600,align='middle'):
 return f'<text x="{x}" y="{y}" fill="{c}" font-size="{sz}" font-weight="{weight}" text-anchor="{align}">{esc(str(s))}</text>'
def label(x,y,a,b=''):
 return txt(x,y,a,30,NAVY,700)+(txt(x,y+34,b,24,SLATE,500) if b else '')
def divider(x):return line(x,87,x,342,'#d2d2d7',2)
def arrow(x,y,X,Y,c=BLUE):return line(x,y,X,Y,c,5,'arrg' if c==TEAL else 'arr')
def server(x,y,w=119,h=132):
 s=rect(x,y,w,h,NAVY,'none',12)
 for j in range(3):
  yy=y+12+j*(h-20)/3
  s+=rect(x+12,yy,w-24,(h-32)/3,'#4e5968','none',5)+circle(x+w-24,yy+11,4,'#7ad9ce')+line(x+20,yy+13,x+w-40,yy+13,'#a9c4de',3)
 return s
def file(x,y,w=88,h=100,c=BLUE):
 return path(f'M{x} {y} H{x+w-24} L{x+w} {y+24} V{y+h} H{x} Z',c,LIGHT,3)+path(f'M{x+w-24} {y} V{y+24} H{x+w}',c,'none',3)+''.join(line(x+13,y+44+i*16,x+w-13,y+44+i*16,c,3) for i in range(3))
def people(x,y,c=BLUE):
 return circle(x,y,23,c)+path(f'M{x-39} {y+73} V{y+57} Q{x-37} {y+32} {x} {y+33} Q{x+37} {y+32} {x+39} {y+57} V{y+73} Z',c,LIGHT,4)
def car(x,y,c=BLUE):
 return path(f'M{x} {y+55} L{x+25} {y+25} H{x+60} L{x+92} {y} H{x+164} L{x+196} {y+27} L{x+214} {y+33} V{y+65} H{x} Z',c,LIGHT,4)+path(f'M{x+94} {y+9} H{x+153} L{x+179} {y+28} H{x+79} Z',c,WHITE,3)+circle(x+43,y+65,19,NAVY)+circle(x+175,y+65,19,NAVY)
def chip(x,y,w=145,h=90,fill=BLUE):
 s=rect(x,y,w,h,fill,NAVY,8)
 for j in range(5):s+=line(x+15+j*(w-30)/4,y-12,x+15+j*(w-30)/4,y,NAVY,3)+line(x+15+j*(w-30)/4,y+h,x+15+j*(w-30)/4,y+h+12,NAVY,3)
 return s+rect(x+18,y+18,w-36,h-36,LIGHT,NAVY,5)
def computer(x,y,w=155,h=100,fill=LIGHT):
 return rect(x,y,w,h,NAVY,'none',9)+rect(x+10,y+10,w-20,h-20,fill,'none',4)+line(x+w/2,y+h,x+w/2,y+h+18,NAVY,5)+line(x+w/2-37,y+h+20,x+w/2+37,y+h+20,NAVY,5)
def appgrid(x,y,n=3,rows=2):
 return ''.join(rect(x+i*45,y+j*45,35,35,[BLUE,TEAL,GREY,LIGHT,BLUE,GREEN][(i+j*n)%6],'none',8) for j in range(rows) for i in range(n))
def bucket(x,y,w=165,h=120):
 return path(f'M{x} {y+18} L{x+17} {y+h-12} Q{x+w/2} {y+h+10} {x+w-17} {y+h-12} L{x+w} {y+18}',TEAL,GREEN,4)+f'<ellipse cx="{x+w/2}" cy="{y+18}" rx="{w/2}" ry="18" fill="#ffffff" stroke="{TEAL}" stroke-width="4"/>'+path(f'M{x+18} {y+67} Q{x+w/2} {y+87} {x+w-18} {y+67}',TEAL,'none',3)
def clock(x,y):
 return circle(x,y,42,WHITE,BLUE,4)+path(f'M{x} {y-22} V{y} L{x+18} {y+12}',BLUE,'none',5)
def wave(x,y,w,amp,c):
 return path('M'+' L'.join(f'{x+i*w/64:.1f},{y+amp*sin(i*pi/8):.1f}' for i in range(65)),c,'none',4)
def plate(title,desc,art,foot):
 # Larger labels are deliberate: 30px at 1200px = 3.65mm at full 146mm book width.
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" font-family="{FONT}" data-visual-system="{VERSION}"><title>{esc(title)}</title><desc>{esc(desc)}</desc><defs><marker id="arr" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6 Z" fill="{BLUE}"/></marker><marker id="arrg" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0 L6 3 L0 6 Z" fill="{TEAL}"/></marker></defs>'+rect(0,0,W,H,WHITE,'#d2d2d7',18,2)+txt(36,48,title,38,NAVY,750,'start')+line(36,69,1164,69,'#d2d2d7',2)+art+rect(18,365,1164,49,PAPER,'none',12)+txt(36,398,foot,25,SLATE,550,'start')+'</svg>\n'
plates={}
def add(id,title,desc,art,foot,source):
 assert id not in plates
 plates[id]={'title':title,'desc':desc,'svg':plate(title,desc,art,foot),'foot':foot,'source':source}
# 1: the actual thermodynamic separation, not just three arrows
art=divider(600)+txt(300,110,'旧方案：同一汽缸冷却再加热',30)+txt(900,110,'新方案：在另一个容器冷凝',30)
for x in (130,710):
 art+=rect(x,143,182,159,'#fff1df',ORANGE,12,4)+rect(x+17,183,148,22,'#a35c18','none',2)+line(x+91,183,x+91,131,NAVY,5)+''.join(path(f'M{x+34+k*44} 273 q-15 -20 0 -38 t0 -38',ORANGE,'none',3) for k in range(3))
art+=path('M312 251 H405 V288',BLUE,'none',8,'arr')+circle(405,305,13,LIGHT,BLUE)+txt(300,339,'冷水进入汽缸，消耗热量',27,SLATE,550)+path('M892 251 H991',BLUE,'none',7,'arr')+rect(995,213,133,91,LIGHT,BLUE,11)+wave(1007,252,109,6,BLUE)+txt(900,339,'汽缸保持热，冷凝器保持冷',27,SLATE,550)
add('1-1','瓦特如何降低蒸汽机燃料浪费','旧方案与独立冷凝器的原理对照，不是精确图纸。',art,'1765 独立冷凝器模型｜1775 制造合作进入新阶段','https://collection.sciencemuseumgroup.org.uk/objects/co50928/watts-second-separate-condenser-1765')
# 4: real quantitative proportion, not decorative bar.
art=txt(32,109,'Model T相关装配用时',29,NAVY,700,'start')+txt(32,160,'旧方法',30,NAVY,600,'start')+rect(245,122,800,54,GREY,'none',10)+txt(1060,159,'750分',33,NAVY,700,'start')+txt(32,241,'移动装配线',30,NAVY,600,'start')+rect(245,203,800*(93/750),54,BLUE,'none',10)+txt(365,242,'93分',33,BLUE,750,'start')+line(245,272,1045,272,'#b8c2cc',2)+txt(245,303,'0',24,SLATE,500)+txt(1045,303,'750分钟',24,SLATE,500)+txt(32,344,'约缩短88%（装配过程用时）',29,TEAL,700,'start')
add('4-2','同一辆车的装配：750分钟与93分钟','按亨利福特博物馆记载计算，相关装配用时不等于每名工人工时或全流程生产时间。',art,'1913试验至1914年中｜同一指标、同一起点，非员工工时','https://www.thehenryford.org/collections/explore/artifact/32068?AssetId=THF707765')
# TPS
art=rect(65,105,1050,197,PAPER,'none',14)+txt(85,139,'前工序',31,NAVY,700,'start')+txt(1110,139,'后工序',31,NAVY,700,'end')+rect(100,163,250,102,WHITE,'#c4cad1')+''.join(rect(117+i*55,183,44,63,BLUE,'none',6) for i in range(4))+rect(850,163,230,102,WHITE,'#c4cad1')+car(855,181)+arrow(371,178,822,178)+txt(600,166,'按需送件',24,BLUE,600)+arrow(825,250,374,250,TEAL)+txt(600,281,'看板将需求向上游传回',26,TEAL,650)+circle(600,215,24,WHITE,RED,4)+line(589,215,611,215,RED,6)+txt(600,342,'异常就停线查原因，不让次品流下去',31,NAVY,700)
add('5-1','丰田生产方式：物流向前，需求信号向后','看板拉动与自働化示意；停线是质量控制，而非停工本身创造收益。',art,'准时化 + 自働化｜低库存需要可靠供应，极端中断需韧性','https://global.toyota/en/company/vision-and-philosophy/production-system/')
# Visa: authorization vs clearing
art=people(95,160)+label(95,285,'持卡人')+rect(190,125,177,115,LIGHT,BLUE)+txt(278,166,'商户',32)+txt(278,204,'收单方',30,BLUE)+rect(488,125,225,115,NAVY)+txt(600,174,'Visa 网络',34,WHITE)+txt(600,210,'路由 / 清算',25,WHITE)+rect(833,125,215,115,GREEN,TEAL)+txt(940,166,'发卡方',32)+txt(940,204,'授权账户',30,TEAL)+arrow(136,176,185,176)+arrow(371,155,482,155)+arrow(719,155,827,155)+arrow(826,214,719,214,TEAL)+arrow(482,214,371,214,TEAL)+txt(600,285,'蓝：授权请求　绿：授权回应',27,SLATE)+path('M278 306 V335 H940 V306',TEAL,'none',4,'arrg',8)+txt(600,325,'随后依规则清算、结算',27,TEAL,700)
add('7-1','一笔刷卡交易经过哪些机构？','四方支付简化机制，授权与后续清算结算分开；未画手续费或信用风险全部细节。',art,'Visa主要经营网络｜交易金额不是Visa的营业收入','https://www.visa.co.uk/about-visa.html')
# transistor: signal gain, separate supply energy
art=wave(53,190,260,15,BLUE)+txt(180,145,'弱信号',30,BLUE,700)+arrow(324,190,439,190)+rect(450,130,300,143,LIGHT,BLUE,18)+txt(474,165,'晶体管',32,BLUE,800,'start')+path('M505 220 H550 L597 182 L648 220 H695 M597 182 V120',NAVY,'none',7)+txt(600,109,'外部供电',27,SLATE)+arrow(750,190,845,190)+wave(856,190,285,54,TEAL)+txt(1000,116,'更强的信号',30,TEAL,700)+label(600,316,'用电信号控制电流','不凭空产生能量；也能作为开关')
add('9-3','晶体管：小信号控制更大的电流','示意信号放大及外部电源，不是1947年点接触晶体管接线图。',art,'1947 点接触晶体管｜1956 相关发明获诺贝尔物理学奖','https://www.computerhistory.org/siliconengine/invention-of-the-point-contact-transistor/')
# Fiber actual loss and waveguide
art=txt(50,105,'玻璃截面与光的传播（非比例）',28,NAVY,700,'start')+rect(60,124,1080,128,'#dce8f3',BLUE,54,3)+rect(81,157,1038,62,'#b4dbf9',BLUE,25,2)+path('M100 188 L210 160 320 216 430 160 540 216 650 160 760 216 870 160 980 216 1098 189',BLUE,'none',5,'arr')+txt(150,280,'光源',29,BLUE,700)+txt(600,280,'芯层与包层共同导引光',29,NAVY,700)+txt(1050,280,'接收器',29,TEAL,700)+txt(50,338,'历史样本 16–17 dB/km',33,TEAL,750,'start')+txt(1140,338,'当时目标约20 dB/km',29,SLATE,600,'end')
add('10-1','光纤：让携带信息的光走得更远','几何光线表示导引概念，非精密波导场图；数值为1970历史实验损耗。',art,'1970年康宁低损耗样本｜不是现代网络的损耗或传输速率','https://catalog.corning.com/worldwide/en/markets/Optical-Communications-Market/streamlined-connectivity/timeline-1970.html')
# System/360
art=file(52,145,102,123)+txt(103,305,'软件',29,BLUE,700)+arrow(170,196,262,196)+rect(272,108,260,196,GREEN,TEAL)+txt(402,168,'兼容架构',34,TEAL,750)+txt(402,214,'统一指令体系',27)+txt(402,251,'保留软件资产',28)+path('M532 205 H600 V123 H670 M600 205 H670 M600 205 V289 H670',TEAL,'none',4,'arrg')+server(685,85,78,75)+txt(807,128,'较小系统',28,NAVY,700,'start')+server(683,166,105,92)+txt(819,218,'较大系统',28,NAVY,700,'start')+server(685,265,130,76)+txt(846,311,'更强性能',28,NAVY,700,'start')
add('11-2','不同性能的机器，共用一套软件架构','1964年System/360兼容家族教学简图，设备非实物形状；软件基本可复用并非无条件兼容。',art,'1964 年首次宣布五种型号｜性能跨度约50∶1（计算机历史博物馆）','https://www.computerhistory.org/timeline/1964/')
# CoWoS layered side section
art=rect(60,297,1080,50,'#96adc2',NAVY,7)+txt(600,331,'封装基板',29,NAVY,700)+rect(142,253,915,35,'#b4d6e8',NAVY,6)+txt(600,278,'中介层：高密度互连',25,NAVY,700)+''.join(circle(x,242,5,ORANGE) for x in range(170,1055,30))+rect(405,116,390,120,BLUE,NAVY,8)+txt(600,180,'逻辑芯片',38,WHITE,750)+txt(600,212,'计算',27,WHITE)+''.join(rect(x,105+j*25,175,25,['#c6e7df','#9cd4c7'][j%2],TEAL,3,2) for x in (194,831) for j in range(5))+txt(280,91,'HBM',32,TEAL,750)+txt(918,91,'HBM',32,TEAL,750)+arrow(365,235,405,235,TEAL)+arrow(831,235,796,235,TEAL)
add('12-3','CoWoS：让逻辑芯片和高带宽存储靠近','CoWoS-S代表性剖面示意，非真实封装布局；不同CoWoS产品有不同中介层。',art,'逻辑芯片 + HBM + 中介层 + 基板｜带宽、散热及良率需一并验证','https://3dfabric.tsmc.com/english/dedicatedFoundry/technology/cowos.htm')
# EUV optics
art=circle(90,155,27,ORANGE)+path('M42 105 H90 V127',RED,'none',6,'arr')+txt(92,216,'锡滴光源',28,NAVY,700)+path('M112 150 L300 103 L466 237 L643 103 L830 235 L1010 125',BLUE,'none',5,'arr')+''.join(path(f'M{x-46} {y+16} Q{x} {y-17} {x+46} {y+16}',NAVY,'none',10) for x,y in [(300,103),(466,237),(643,103),(830,235)])+rect(942,81,155,39,NAVY)+''.join(rect(954+i*30,86,15,29,'#b4dbf9','none',1) for i in range(5))+txt(1155,155,'反射掩模',26,NAVY,700,'end')+arrow(1010,124,1010,257)+rect(915,260,200,42,LIGHT,BLUE,10)+''.join(line(935+i*36,270,935+i*36,291,BLUE,7) for i in range(5))+txt(1016,339,'晶圆图形',30,TEAL,750)+txt(555,324,'真空中用反射光学系统导引极紫外光',29,SLATE,650)
add('13-3','EUV光刻：用反射镜传递短波长的光','极紫外光刻概念光路，镜数与光路不代表真实设备结构；实际有光源、照明、投影等复杂模块。',art,'13.5 nm波长不是芯片线宽｜量产还需对准、缺陷、吞吐与可靠性','https://www.asml.com/en/products/euv-lithography-systems')
# App Store
art=computer(55,113,190,125)+appgrid(82,137)+txt(150,308,'开发者',31,BLUE,700)+arrow(255,175,396,175)+rect(410,92,380,217,LIGHT,BLUE,18)+appgrid(530,117,3,2)+txt(600,251,'审核 / 分发 / 结算',29,NAVY,700)+txt(600,285,'App Store',28,BLUE,750)+arrow(800,175,946,175)+rect(963,94,118,237,NAVY,'none',20)+rect(972,121,100,176,WHITE,'none',7)+appgrid(980,141,2,3)+txt(1021,353,'用户',30,TEAL,700)
add('14-3','App Store：开发者不再逐个寻找用户','平台连接开发者与用户的机制，不是苹果真实界面；平台准入、费用与竞争也需考察。',art,'2008 首发超过500款应用｜首个周末下载超过1000万次（苹果）','https://www.apple.com/newsroom/2008/07/14iPhone-App-Store-Downloads-Top-10-Million-in-First-Weekend/')
# AWS S3
art=file(65,107,108,131)+file(151,143,108,131,TEAL)+txt(158,312,'照片 / 日志 / 文件',28,NAVY,700)+arrow(277,183,438,183)+txt(358,148,'PUT',26,BLUE,750)+bucket(463,102,270,162)+txt(598,226,'对象键 + 数据',27,TEAL,700)+txt(598,287,'Bucket 对象存储',31,NAVY,750)+arrow(744,183,885,183)+txt(816,148,'GET',26,BLUE,750)+computer(903,124,218,135)+txt(1012,183,'应用或分析',27,BLUE,750)+txt(1012,216,'按键读取',26,SLATE)+txt(1012,312,'无需先采购硬盘',28,SLATE,600)
add('15-1','S3：按对象存取数据，不租一整块磁盘','HTTP/API对象存储示意；对象键不同于POSIX文件路径，可靠性与费用依具体类别和配置。',art,'2006年3月14日上线｜容量、请求、流出及存储类型均可能影响费用','https://aws.amazon.com/about-aws/our-origins/')
# EC2
art=server(62,111,170,170)+txt(147,326,'自建：先购机器',29,SLATE,700)+divider(300)+txt(741,108,'云端：按工作量启停实例',31,BLUE,750)+rect(339,130,790,164,PAPER,'none',16)+server(361,150,142,121)+server(516,150,142,121)+rect(676,146,130,127,LIGHT,BLUE)+rect(822,146,130,127,LIGHT,BLUE)+rect(967,146,130,127,GREEN,TEAL)+txt(741,201,'实例 A',27,BLUE,700)+txt(887,201,'实例 B',27,BLUE,700)+txt(1032,201,'按需新增',26,TEAL,700)+txt(740,247,'启动',25,BLUE)+txt(887,247,'运行',25,BLUE)+txt(1032,247,'释放',25,TEAL)+txt(741,335,'平台管理物理资源；客户仍管理实例及应用',29,NAVY,700)
add('15-2','EC2：服务器从采购项目变为可租的资源','虚拟实例有各自规格与运行周期；没有示意真实底层容量映射。',art,'2006年8月推出｜同负载比较算力、存储、网络及维护总成本','https://aws.amazon.com/about-aws/our-origins/')
# Lambda: draw idle gaps vs billed execution
art=txt(44,111,'持续运行实例',30,NAVY,700,'start')+rect(314,83,820,52,GREY,'none',6)+rect(390,83,100,52,BLUE,'none',4)+rect(820,83,100,52,BLUE,'none',4)+txt(44,190,'事件触发函数',30,NAVY,700,'start')+line(314,180,1134,180,'#b8c2cc',4)+rect(390,154,100,52,TEAL,'none',4)+rect(820,154,100,52,TEAL,'none',4)+arrow(440,236,440,213,TEAL)+arrow(870,236,870,213,TEAL)+txt(440,267,'上传图片',27,TEAL,750)+txt(870,267,'收到消息',27,TEAL,750)+line(314,290,1134,290,SLATE,2)+txt(314,322,'开始',26,SLATE)+txt(1134,322,'时间',26,SLATE)+txt(600,350,'灰：等待　蓝/绿：执行工作（示意，不是费用比例）',27,SLATE,600)
add('15-3','Lambda：有事件才运行函数','教学时间轴展示空闲与执行；实际账单还受请求、执行时间、内存和配置等影响。',art,'2014年11月推出｜空闲期仍有底层机器；客户无需管理常驻实例','https://aws.amazon.com/jp/about-aws/whats-new/2014/11/13/introducing-aws-lambda/')
# Search specifically linked pages not invented ranking formula
art=rect(46,110,288,212,PAPER,'none',15)+''.join(line(90,155,200,208,'#90a2b2',3) for _ in range(1))+line(280,155,200,208,'#90a2b2',3)+line(90,267,200,208,'#90a2b2',3)+line(280,267,200,208,'#90a2b2',3)+''.join(circle(x,y,31,WHITE,BLUE,4) for x,y in [(90,155),(280,155),(90,267),(280,267)])+circle(200,208,44,BLUE)+txt(200,216,'页',34,WHITE,750)+arrow(346,210,448,210)+rect(462,127,248,162,GREEN,TEAL,15)+txt(586,176,'抓取、索引',31,TEAL,700)+txt(586,221,'相关性排序',31,TEAL,700)+txt(586,257,'链接等多个信号',25,SLATE)+arrow(722,210,814,210)+computer(828,97,318,202)+rect(850,123,274,38,WHITE,'#a5b7c8',6)+txt(987,151,'查找附近的图书馆',26,NAVY,600)+''.join(rect(850,175+i*38,220-i*20,16,[BLUE,TEAL,'#8ba4c4'][i],'none',4) for i in range(3))+txt(987,280,'相关网页（示意）',26,SLATE)
add('16-1','Google搜索：从网页关系找到相关信息','抓取、索引和排序的简化过程，链接只是众多排名信号之一；非真实搜索界面或算法。',art,'1998年Google成立｜广告与自然结果不同，用户仍须核实来源','https://about.google/company-info/our-story/')
# ChatGPT
art=people(82,143)+rect(145,91,220,100,LIGHT,BLUE,14)+txt(255,132,'请解释光纤',28,BLUE,700)+txt(255,167,'像给中学生讲',25,SLATE)+arrow(372,144,474,144)+rect(486,95,242,157,NAVY,'none',15)+''.join(circle(517+i*58,133+j*36,10,['#87c1f4','#72c6bb','#ffffff'][(i+j)%3]) for i in range(4) for j in range(3))+txt(607,233,'语言模型',32,WHITE,750)+arrow(742,144,839,144)+rect(852,90,296,108,GREEN,TEAL,14)+txt(1000,133,'候选解释',33,TEAL,750)+txt(1000,172,'可能正确，也可能错误',25,SLATE)+path('M1000 205 V270 H605 V254',TEAL,'none',4,'arrg',7)+txt(801,305,'用户反馈不等于事实证明',28,TEAL,700)+txt(82,337,'独立查证 + 人的判断',28,NAVY,700,'start')
add('17-2','ChatGPT：用对话交付候选答案','人类反馈和独立事实校验不同；对话只是应用入口，不是实时自动训练示意。',art,'2022年11月30日研究预览｜首发公告已明确存在似是而非的错误','https://openai.com/index/chatgpt/')
# Penicillin: draw scale progression and purification
art=path('M86 100 H178 M108 100 V152 L63 252 Q59 277 88 283 H177 Q206 277 202 252 L157 152 V100',TEAL,GREEN,5)+wave(80,239,105,6,TEAL)+label(132,331,'培养瓶')+arrow(216,198,310,198)+rect(330,119,194,160,LIGHT,BLUE,23)+path('M427 94 V249 M381 207 H473 M391 249 H463',BLUE,'none',6)+label(427,331,'种子罐')+arrow(530,198,606,198)+rect(622,91,205,194,GREEN,TEAL,29)+path('M724 75 V251 M662 205 H785 M675 249 H773',TEAL,'none',7)+''.join(circle(656+i*42,164+j*38,6,WHITE,TEAL,2) for i in range(4) for j in range(3))+label(724,331,'大型发酵罐')+arrow(837,196,916,196)+rect(931,131,175,130,WHITE,NAVY,15)+''.join(line(947,156+i*28,1090,156+i*28,TEAL,5) for i in range(3))+label(1018,331,'分离 / 提纯')
add('18-1','青霉素：从实验室小瓶到工业发酵罐','分级培养与后续分离提纯概念示意，不是培养配方、制造流程参数或用药建议。',art,'1944年辉瑞布鲁克林工厂启用｜14个7500加仑罐（ACS历史）','https://www.acs.org/education/whatischemistry/landmarks/penicillin.html')
# Herceptin: selection based on test plus binding
art=txt(240,105,'检测肿瘤特征',31,NAVY,750)+circle(240,215,83,LIGHT,BLUE,5)+''.join(path(f'M{240+83*cos(i*pi/4):.1f} {215+83*sin(i*pi/4):.1f} l{25*cos(i*pi/4):.1f} {25*sin(i*pi/4):.1f}',TEAL,'none',9) for i in range(8))+txt(240,222,'肿瘤细胞',27,BLUE,700)+arrow(341,214,470,214)+rect(484,132,230,157,GREEN,TEAL,15)+txt(599,181,'HER2检测',34,TEAL,750)+txt(599,222,'结合临床证据',28,NAVY)+txt(599,260,'判断适用人群',28,NAVY)+arrow(723,214,836,214)+circle(981,214,83,LIGHT,BLUE,5)+path('M981 104 V128 M948 80 L981 104 1014 80 M1044 163 L1062 146 M1042 123 L1062 146 1085 143',TEAL,'none',10)+path('M981 131 V159 M1042 153 L1017 170',TEAL,'none',9)+txt(981,220,'靶向结合',30,TEAL,750)+txt(981,334,'治疗效果仍需临床验证',27,SLATE,650)
add('19-1','Herceptin：先识别适用人群，再谈靶向治疗','HER2相关靶向抗体简化示意；不是分子实物结构、临床疗效保证或诊疗指导。',art,'1998年FDA批准特定适应证｜检测、风险收益、监测缺一不可','https://www.accessdata.fda.gov/drugsatfda_docs/appletter/1998/trasgen092598L.pdf')
# Illumina SBS cycling and output
art=rect(48,107,344,190,NAVY,'none',18)+''.join(circle(86+i*53,145+j*45,12,[BLUE,TEAL,'#e9b86e','#c7dafa'][(i*2+j)%4]) for j in range(3) for i in range(6))+txt(220,331,'许多DNA片段并行成像',27,NAVY,700)+arrow(404,199,484,199)+rect(499,106,230,193,LIGHT,BLUE,15)+txt(614,148,'加入并识别',31,BLUE,750)+txt(614,191,'一个碱基',31,NAVY,750)+path('M548 224 Q614 277 680 224',TEAL,'none',6,'arrg')+txt(614,291,'进入下一循环',26,TEAL,700)+arrow(742,199,830,199)+rect(844,107,310,190,WHITE,'#a5b7c8',14)+''.join(txt(876,151+i*37,s,29,[BLUE,TEAL,NAVY,BLUE][i],650,'start') for i,s in enumerate(['A C T G A C','G A T C C T','C T G A A G','A T C T G A']))+txt(999,331,'得到序列，再分析含义',27,NAVY,700)
add('20-1','边合成边测序：让大量序列同时被读取','荧光可逆终止法的概念图；亮点颜色不是具体仪器化学编码，不是基因诊断。',art,'读取（测量）≠ 理解（解释）≠ 治疗（验证）','https://www.illumina.com/science/technology/next-generation-sequencing/sequencing-technology.html')
def generate():
 DIR.mkdir(parents=True,exist_ok=True)
 meta={}
 for key,item in sorted(plates.items(),key=lambda kv:tuple(map(int,kv[0].split('-')))):
  path=DIR/f'product-{key}.svg';path.write_text(item['svg'])
  meta[key]={k:v for k,v in item.items() if k!='svg'}
  meta[key]['image']=str(path.relative_to(ROOT))
 (DIR.parent/'wide-products.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n')
 return meta
if __name__=='__main__':print('Generated',len(generate()),'distinct wide product plates')
