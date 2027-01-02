#!/usr/bin/env python3
"""Rebuild the durable reading edition from its hand-edited story source.
No network required. The featured roster and ranking are read, never modified.
"""
from pathlib import Path
import json, os, re
from html import escape
from apple_diagrams import VERSION, FONT
from generate_book_spreads import generate as generate_spreads
ROOT=Path(__file__).resolve().parents[1]
DIR=ROOT/'history/civilization/book'
REL='history/civilization/book/'
D=json.loads((ROOT/'history/civilization50.json').read_text())
C=json.loads((ROOT/'history/civilization/deep/classic-stories.json').read_text())
R={r['slug']:r for r in D['ranking']['rows']}
S={s['slug']:s for s in C['stories']+D['selection']['newStories']}
F={c['slug']:c for g in D['groups'] for c in g['companies']}
P=[
 ('机器取得力量','能源、动力和基础设施','没有稳定的动力，工业无法扩大。01—03章节追踪热、油、电如何转变为可靠供给。',1,3,'#0066cc'),
 ('生产与交易变成系统','制造、流通、金融、文化','机器要与人、工厂、门店、规则及故事连接，规模才能真正走进生活。',4,8,'#087f83'),
 ('把信息做成基础设施','通信、光、计算、精密制造','信号、晶体管、兼容性与工艺分别解决信息的传送、处理和复制。',9,13,'#7453b7'),
 ('软件与AI走向普通人','移动互联网、云、人工智能','当计算像工具一样随取随用，信息入口和软件组织改变；可靠性和验证成本仍然重要。',14,17,'#0066cc'),
 ('科学成果走进生命健康','抗生素、精准治疗、基因测序','与数字产业并行的历史线索：科学发现如何通过验证、生产和医疗制度惠及患者。',18,20,'#287946'),
]
INK='#1d1d1f'; MUTED='#6e6e73'; LINE='#d2d2d7'; BLUE='#0066cc'; PAPER='#f5f5f7'; WHITE='#ffffff'
def txt(x,y,s,sz=24,color=INK,weight=500,align='start'):
 return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{color}" font-weight="{weight}" text-anchor="{align}">{escape(s)}</text>'
def rect(x,y,w,h,fill=WHITE,stroke='none',r=13):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
def line(x,y,x2,y2,stroke=BLUE,sw=3,arrow=False):
 return f'<path d="M{x} {y} L{x2} {y2}" stroke="{stroke}" stroke-width="{sw}" fill="none"'+(' marker-end="url(#arrow)"' if arrow else '')+'/>'
def path(d,stroke=BLUE,fill='none',sw=3):
 return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
def circle(x,y,r,fill=WHITE,stroke=LINE):
 return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
def svg(w,h,title,desc,body):
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" data-visual-system="{VERSION}" font-family="{FONT}"><title>{escape(title)}</title><desc>{escape(desc)}</desc><defs><marker id="arrow" markerWidth="9" markerHeight="9" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8" fill="none" stroke="{BLUE}" stroke-width="1.5"/></marker></defs>{body}</svg>\n'
def wrap(s,n):
 # Chinese text, Latin punctuation etc. Conservative visual measure, no splitting ASCII words.
 parts=re.findall(r'[A-Za-z0-9./+-]+|.',s); lines=[]; cur=''; count=0
 for p in parts:
  weight=sum(.55 if ord(c)<128 else 1 for c in p)
  if count+weight>n and cur:lines.append(cur);cur='';count=0
  cur+=p;count+=weight
 if cur:lines.append(cur)
 return lines
def textwrap(x,y,s,n,sz=22,lh=30,color=INK,weight=500):
 return ''.join(txt(x,y+i*lh,l,sz,color,weight) for i,l in enumerate(wrap(s,n)))
# Each schematic uses concrete objects and the physical or information relationship between them,
# not a photograph or a generic icon. Four schematic details are drawn at 0..220, 0..120.
def shape(kind):
 s=''; a=BLUE; b='#087f83'; g=LINE; d=INK
 def R(x,y,w,h,fill=WHITE,stroke=d,r=6):return rect(x,y,w,h,fill,stroke,r)
 def L(x,y,x2,y2,stroke=a,sw=3,arrow=False):return line(x,y,x2,y2,stroke,sw,arrow)
 def P(p,stroke=a,fill='none',sw=3):return path(p,stroke,fill,sw)
 def O(x,y,r,fill=WHITE,stroke=d):return circle(x,y,r,fill,stroke)
 if kind=='mine':
  s=R(22,12,50,91,PAPER)+P('M72 84 H198 V105 H22',d,'#eaf3ff')+P('M48 90 V24 H145 V50',a)+R(130,41,37,24,'#e8e8ed')+P('M83 105 Q98 95 114 105 T145 105 T176 105',b)
 elif kind=='condenser':
  s=R(28,22,70,86,WHITE)+R(40,43,46,22,'#e8e8ed')+L(63,43,63,7,d)+R(140,55,53,46,'#eaf3ff')+P('M98 78 H140',a)+P('M152 70 Q171 55 181 75 T161 95',b)+L(166,55,166,25,b)
 elif kind=='factory':
  s=P('M15 107 V51 L60 28 V52 L105 29 V52 L151 28 V52 H202 V107 Z',d,PAPER)+R(161,6,17,46,'#e8e8ed')+''.join(R(x,75,22,22,'#eaf3ff') for x in (36,78,120,162))
 elif kind=='saving':
  s=R(24,28,73,78,PAPER)+R(124,51,73,55,'#eaf5ef')+L(34,65,87,65,d)+L(134,78,187,78,b)+L(104,49,117,49,a,3,True)
 elif kind=='barrels':
  s=''.join(R(x,y,38,43,'#e8e8ed')+L(x,y+10,x+38,y+10,d)+L(x,y+31,x+38,y+31,d) for x,y in [(18,55),(64,55),(110,55),(156,55),(41,10),(87,10),(133,10)])
 elif kind=='rail':
  s=L(12,94,210,94,d)+L(12,103,210,103,d)+''.join(L(x,88,x,110,d,2) for x in range(18,210,20))+R(25,33,72,48,'#eaf3ff')+R(113,33,72,48,'#e8e8ed')+L(97,58,113,58,d)+''.join(O(x,84,9,WHITE,d) for x in (43,81,132,171))
 elif kind=='network':
  s=''.join(L(110,57,x,y,a,3) for x,y in [(30,22),(184,22),(30,98),(184,98)])+O(110,57,22,'#d8e8fa',a)+''.join(O(x,y,13,WHITE,d) for x,y in [(30,22),(184,22),(30,98),(184,98)])
 elif kind=='split':
  s=R(81,10,59,28,'#eaf3ff',a)+P('M110 38 V56 M30 56 H192 M30 56 V76 M110 56 V76 M192 56 V76',d)+''.join(R(x-21,76,42,28,WHITE,d) for x in (30,110,192))
 elif kind=='water':
  s=P('M13 14 H98 V60 H207 V109 H13 Z',b,'#eaf3ff')+P('M27 26 H91 V68 H196 M27 44 H76 V83 H196',a)+O(119,84,20,WHITE,d)+P('M119 64 V104 M99 84 H139 M105 70 L133 98 M105 98 L133 70',d)
 elif kind=='generator':
  s=O(112,59,43,PAPER,d)+O(112,59,26,'#eaf3ff',a)+L(18,59,69,59,d)+L(155,59,202,59,d)+P('M98 59 Q105 35 112 59 T126 59',b)
 elif kind=='grid':
  s=P('M33 108 L70 11 L107 108 M49 68 H91 M59 38 H80 M118 108 L155 11 L192 108 M134 68 H176 M144 38 H165',d)+P('M70 11 Q113 45 155 11 M49 68 Q91 90 134 68',a)
 elif kind=='homes':
  s=''.join(P(f'M{x} 61 L{x+25} 33 L{x+50} 61 V105 H{x} Z',d,'#eaf3ff')+R(x+18,76,15,29,WHITE) for x in (20,84,148))
 elif kind=='parts':
  s=''.join(R(x,y,35,32,'#e8e8ed') for x,y in [(22,19),(70,19),(118,19),(166,19),(22,67),(70,67),(118,67),(166,67)])
 elif kind=='line':
  s=L(19,98,199,98,d,6)+''.join(O(x,100,7,WHITE,d) for x in range(26,205,23))+''.join(P(f'M{x} 80 L{x+9} 61 H{x+36} L{x+47} 80 Z',d,'#eaf3ff') for x in (22,85,148))+L(38,36,185,36,a,3,True)
 elif kind=='people':
  s=''.join(O(x,31,13,WHITE,d)+P(f'M{x-21} 100 V77 Q{x} 48 {x+21} 77 V100',a,'#eaf3ff') for x in (40,110,180))
 elif kind=='car':
  s=P('M18 79 L38 64 L65 36 H149 L175 63 L202 69 V97 H18 Z',d,'#eaf3ff')+R(73,45,30,17,WHITE)+R(109,45,35,17,WHITE)+O(54,95,15,WHITE,d)+O(167,95,15,WHITE,d)
 elif kind=='order':
  s=R(55,12,110,99,WHITE,d)+''.join(L(76,y,144,y,a,3) for y in (35,53,71,89))+P('M64 34 L70 40 L80 27',b)
 elif kind=='kanban':
  s=R(15,32,65,60,PAPER)+R(139,32,65,60,'#eaf3ff')+L(139,43,85,43,b,3,True)+L(80,85,135,85,a,3,True)
 elif kind=='stop':
  s=L(18,93,202,93,d,5)+R(35,54,45,34,'#e8e8ed')+R(140,54,45,34,'#e8e8ed')+O(110,57,26,'#fceee9','#bd4349')+L(99,57,121,57,'#bd4349',6)
 elif kind=='check':
  s=O(110,62,42,'#eaf5ef',b)+P('M86 62 L104 81 L138 42',b,'none',7)
 elif kind=='store':
  s=R(32,42,155,63,WHITE,d)+P('M22 43 L42 17 H177 L198 43 Z',d,'#eaf3ff')+R(94,63,32,42,PAPER)+R(42,59,33,22,'#e8e8ed')+R(143,59,33,22,'#e8e8ed')
 elif kind=='warehouse':
  s=P('M22 103 V42 L110 10 L198 42 V103 Z',d,'#eaf3ff')+''.join(R(x,63,35,40,WHITE) for x in (42,92,142))
 elif kind=='shelf':
  s=R(27,12,166,100,WHITE,d)+''.join(L(30,y,190,y,d) for y in (43,77))+''.join(R(x,y,19,21,'#d8e8fa',a,3) for y in (19,50,84) for x in (40,73,106,139))
 elif kind=='cart':
  s=P('M20 19 H49 L66 83 H176 L196 42 H57 M66 83 L59 98 H179',d,'#eaf3ff')+O(82,105,9,WHITE,d)+O(162,105,9,WHITE,d)
 elif kind=='card':
  s=R(23,23,174,83,'#eaf3ff',a,10)+R(36,44,35,27,'#e8e8ed',d)+L(36,88,102,88,d)+L(105,88,171,88,d)
 elif kind=='terminal':
  s=R(65,11,90,103,PAPER,d,14)+R(78,25,64,36,'#eaf3ff')+''.join(O(x,y,4,WHITE,d) for x in (90,110,130) for y in (73,88,103))
 elif kind=='bank':
  s=P('M20 34 L110 8 L200 34 Z',d,'#eaf3ff')+L(20,104,200,104,d,5)+''.join(R(x,44,15,52,'#e8e8ed') for x in (40,79,118,157))
 elif kind=='settle':
  s=R(15,24,71,70,PAPER)+R(134,24,71,70,'#eaf3ff')+L(86,44,130,44,a,3,True)+L(134,74,90,74,b,3,True)
 elif kind=='film':
  s=R(24,12,172,100,PAPER,d)+R(39,28,142,68,'#eaf3ff')+P('M92 43 L92 81 L132 62 Z',a,a)+''.join(R(x,y,11,7,WHITE,d,1) for x in range(31,189,23) for y in (16,101))
 elif kind=='screen':
  s=R(30,13,160,83,'#eaf3ff')+P('M90 96 V108 H130 V96',d)+P('M98 37 L98 71 L132 54 Z',a,a)
 elif kind=='park':
  s=P('M19 108 V62 H48 V42 H75 V62 H94 V20 L110 5 L126 20 V62 H145 V42 H172 V62 H201 V108 Z',d,'#eaf3ff')+P('M93 108 V84 Q110 62 127 84 V108',d,WHITE)
 elif kind=='loop':
  s=O(110,60,39,'#eaf3ff',a)+P('M70 57 A40 40 0 0 1 138 29 M138 29 L129 14 M138 29 L152 23 M150 64 A40 40 0 0 1 82 91 M82 91 L90 106 M82 91 L68 97',a,'none',4)
 elif kind=='phone':
  s=R(37,45,146,55,PAPER,d)+P('M48 42 Q110 2 172 42 L157 59 L130 52 Q110 31 90 52 L63 59 Z',d,'#eaf3ff')+O(110,74,17,WHITE,d)+L(84,107,136,107,d)
 elif kind=='lab':
  s=R(15,15,190,94,PAPER,d)+R(30,31,100,50,WHITE)+P('M38 62 Q49 28 61 57 T84 56 T107 55 T123 47',a)+''.join(O(154,y,7,'#eaf3ff',a) for y in (40,62,84))+L(29,93,190,93,d)
 elif kind=='transistor':
  s=R(63,22,95,55,'#eaf3ff',a)+L(82,77,82,111,d)+L(110,77,110,111,d)+L(140,77,140,111,d)+P('M82 65 V44 L110 65 L140 44 V65',b)
 elif kind=='chip':
  s=R(54,12,112,100,PAPER,d)+R(77,32,66,60,'#eaf3ff',a)+''.join(L(x,0,x,12,d) + L(x,112,x,121,d) for x in range(65,165,15))+''.join(L(42,y,54,y,d)+L(166,y,178,y,d) for y in range(25,110,15))
 elif kind=='laser':
  s=R(13,38,82,45,PAPER)+L(95,60,207,60,a,4,True)+P('M25 59 Q37 41 49 59 T73 59 T90 59',b)
 elif kind=='fiber':
  s=P('M15 30 H205 V90 H15 Z',d,'#eaf3ff')+P('M21 49 L45 77 L72 44 L99 77 L126 44 L154 77 L181 44 L201 60',a,'none',4)
 elif kind=='cable':
  s=O(110,59,50,PAPER,d)+O(110,59,34,'#e8e8ed',a)+''.join(O(x,y,8,WHITE,a) for x,y in [(110,40),(95,60),(125,60),(110,80)])
 elif kind=='computer':
  s=R(24,14,172,84,PAPER,d)+R(39,28,142,56,'#eaf3ff',a)+P('M77 98 H143 L160 111 H60 Z',d,WHITE)
 elif kind=='mainframe':
  s=''.join(R(x,8,w,104,PAPER,d,4)+R(x+7,20,w-14,30,'#eaf3ff',a,2)+''.join(L(x+8,y,x+w-8,y,d,2) for y in (65,75,85,95)) for x,w in [(20,52),(82,62),(155,45)])
 elif kind=='code':
  s=R(24,14,172,92,WHITE,d)+P('M70 37 L47 60 L70 83 M150 37 L173 60 L150 83 M121 31 L99 89',a,'none',4)
 elif kind=='design':
  s=R(24,12,172,96,'#eaf3ff',a)+''.join(L(x,25,x,94,d,2) for x in (56,110,164))+''.join(L(37,y,183,y,d,2) for y in (42,73))+''.join(O(x,y,7,WHITE,a) for x,y in [(56,42),(110,73),(164,42)])
 elif kind=='wafer':
  s=O(110,59,51,'#eaf3ff',a)+''.join(L(65,y,155,y,d,1) for y in (30,45,60,75,90))+''.join(L(x,18,x,100,d,1) for x in (80,95,110,125,140))
 elif kind=='optics':
  s=P('M15 33 L80 61 L124 18 L179 65 L205 44',a,'none',4)+P('M70 37 L91 80 M108 8 L141 36 M162 44 L194 84',d,'none',8)
 elif kind=='expose':
  s=P('M41 14 L68 64 H152 L179 14',a)+L(68,64,152,64,d,5)+R(27,89,166,10,'#eaf3ff',a,2)+''.join(L(x,73,x,87,b,2) for x in (76,93,110,127,144))
 elif kind=='mouse':
  s=R(16,13,149,84,'#eaf3ff',d)+R(30,26,121,58,WHITE,a)+P('M78 41 L104 55 L93 60 L100 77 L95 80 L86 63 L78 71 Z',d,a)+R(178,65,27,42,PAPER,d,10)
 elif kind=='mobile':
  s=R(77,5,66,111,PAPER,d,13)+R(83,18,54,80,'#eaf3ff',a,5)+O(110,106,3,WHITE,d)
 elif kind=='apps':
  s=R(74,5,72,110,PAPER,d,12)+''.join(R(x,y,16,16,'#eaf3ff',a,4) for x in (81,102,123) for y in (20,42,64,86))
 elif kind=='storage':
  s=''.join(f'<ellipse cx="110" cy="{y}" rx="64" ry="15" fill="#eaf3ff" stroke="{a}" stroke-width="3"/>' for y in (85,61,37))+L(46,37,46,85,a)+L(174,37,174,85,a)
 elif kind=='servers':
  s=''.join(R(44,y,132,25,PAPER,d,4)+O(155,y+12,5,'#eaf5ef',b)+L(59,y+12,113,y+12,a) for y in (10,44,78))
 elif kind=='event':
  s=R(15,26,57,60,PAPER,d)+P('M48 34 L28 60 H44 L36 79 L62 50 H45 Z',a,'#eaf3ff')+L(72,57,120,57,a,3,True)+R(129,27,76,60,'#eaf3ff',a)+txt(167,64,'ƒ(x)',24,a,600,'middle')
 elif kind=='cloud':
  s=R(31,19,158,82,'#eaf3ff',a,25)+''.join(R(x,43,34,34,WHITE,a,5) for x in (48,93,138))+L(65,84,155,84,b)
 elif kind=='search':
  s=R(13,27,194,66,WHITE,d,11)+O(46,59,16,'#eaf3ff',a)+L(58,71,72,85,a,4)+L(85,47,180,47,d)+L(85,72,149,72,g)
 elif kind=='ads':
  s=R(13,12,194,96,WHITE,d)+R(27,25,166,29,'#eaf3ff',a)+L(30,72,187,72,d)+L(30,91,158,91,g)
 elif kind=='molecule':
  points=[(26,54),(67,23),(105,58),(146,28),(190,64),(142,101),(69,96)]; s=''.join(L(*points[i],*points[j],a) for i,j in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,2),(2,6),(6,0)])+''.join(O(x,y,11,'#eaf3ff' if i%2 else '#eaf5ef',a if i%2 else b) for i,(x,y) in enumerate(points))
 elif kind=='experiment':
  s=P('M87 12 H133 M99 12 V50 L61 102 H159 L121 50 V12',d,'#eaf3ff')+P('M76 82 Q110 65 144 82',b)+''.join(O(x,y,5,WHITE,b) for x,y in [(99,67),(123,75),(110,90)])
 elif kind=='chat':
  s=R(22,14,145,55,'#eaf3ff',a,12)+P('M45 69 V83 L62 69',a,'#eaf3ff')+R(70,78,130,31,PAPER,d,10)+L(40,34,144,34,a)+L(40,50,117,50,a)
 elif kind=='model':
  pts=[[(37,y) for y in (25,60,95)],[(110,y) for y in (14,44,75,105)],[(183,y) for y in (25,60,95)]];s=''.join(L(x,y,x2,y2,g,2) for left,right in zip(pts,pts[1:]) for x,y in left for x2,y2 in right)+''.join(O(x,y,9,'#eaf3ff',a) for group in pts for x,y in group)
 elif kind=='petri':
  s=O(110,59,49,'#eaf3ff',d)+O(110,59,38,WHITE,g)+''.join(O(x,y,r,'#eaf5ef',b) for x,y,r in [(86,40,9),(120,45,12),(93,75,11),(133,77,7)])
 elif kind=='tank':
  s=R(62,17,96,82,'#eaf3ff',d,25)+L(110,0,110,18,d)+L(110,30,110,87,a)+L(87,60,133,60,a)+L(82,99,82,112,d)+L(138,99,138,112,d)
 elif kind=='vial':
  s=R(78,8,64,19,'#e8e8ed',d,4)+R(73,27,74,81,WHITE,d,12)+R(77,56,66,34,'#eaf5ef',b,5)+L(94,73,126,73,b)
 elif kind=='cell':
  s=O(110,59,44,'#eaf3ff',a)+O(110,59,15,'#eaf5ef',b)+''.join(L(110+dx,59+dy,110+int(dx*1.2),59+int(dy*1.2),b) for dx,dy in [(0,44),(0,-44),(-44,0),(44,0),(-31,-31),(31,31)])
 elif kind=='microscope':
  s=P('M82 12 L115 25 L91 65 L59 48 Z',d,'#eaf3ff')+P('M113 45 Q166 64 137 100 H54 M71 64 H115 M91 65 V96',d,'none',7)
 elif kind=='antibody':
  s=P('M40 15 L110 72 L180 15 M110 72 V111',a,'none',11)+O(40,15,9,'#eaf5ef',b)+O(180,15,9,'#eaf5ef',b)
 elif kind=='dna':
  s=P('M30 10 C180 30 40 91 190 110 M190 10 C40 30 180 91 30 110',a,'none',5)+''.join(L(x,y,220-x,y,b,3) for x,y in [(65,20),(96,37),(110,59),(96,81),(65,100)])
 elif kind=='reads':
  s=''.join(L(x,y,x+w,y,c,5) for x,y,w,c in [(15,20,112,a),(87,41,120,b),(37,61,125,a),(76,82,100,b),(17,103,151,a)])
 elif kind=='align':
  s=''.join(L(27,y,193,y,g,3) for y in (20,44,68,92))+''.join(L(x,y,x+w,y,c,5) for x,y,w,c in [(34,20,89,a),(70,44,109,b),(41,68,121,a),(95,92,80,b)])+L(27,109,193,109,d,4)
 else: raise ValueError(kind)
 return s
patterns=[
 'mine condenser factory saving','barrels rail network split','water generator grid homes','parts line people car','order kanban stop check',
 'store warehouse shelf cart','card terminal bank settle','film screen park loop','phone lab transistor chip','laser fiber cable computer',
 'mainframe code computer network','design wafer chip mobile','laser optics expose wafer','mouse computer apps mobile','storage servers event cloud',
 'search ads molecule experiment','chat model check loop','petri experiment tank vial','cell microscope antibody check','dna reads align check']
feedback={5:'实际需求反向传递，交付与问题反馈进入下一轮',6:'客流增加后才可能支撑批量采购与更低成本',8:'新体验与口碑支持后续创作',17:'测试与反馈回到任务定义；错误结果不应交付'}
def mechanism(c):
 n=c['number']; color=next(p[5] for p in P if p[3]<=n<=p[4]); boxes=c['nodes']; w,h=1440,730
 s=rect(0,0,w,h,WHITE,r=22)+txt(56,59,'核心机制｜'+c['company'],24,color,650)+textwrap(56,115,c['title'],28,42,49,INK,700)
 s+=txt(56,169,'产品发布与能力扩展（非必需调用顺序）' if n==15 else '从约束到可规模化的解决方案',24,MUTED,500)
 kinds=patterns[n-1].split()
 for i,(label,kind) in enumerate(zip(boxes,kinds)):
  x=55+i*340
  s+=rect(x,215,310,255,PAPER,r=22)+f'<g transform="translate({x+45} 230) scale(1.0)">{shape(kind)}</g>'
  head,body=label.split('：',1)
  s+=txt(x+155,386,head,29,INK,700,'middle')+''.join(txt(x+155,421+j*29,t,23,MUTED,500,'middle') for j,t in enumerate(wrap(body,12)))
  if i<3:s+=line(x+312,325,x+334,325,BLUE,3,True)
 if n in feedback:
  s+=path('M1250 471 V510 H210 V477',BLUE,'none',3)+path('M202 485 L210 477 L218 485',BLUE,'none',3)+txt(720,544,feedback[n],21,BLUE,550,'middle')
 else:
  s+=line(85,504,1355,504,LINE,2)+txt(56,543,'决定是否真正创造价值：还要看限制条件、竞争者和社会成本。',22,MUTED,500)
 s+=rect(55,568,1330,110,'#eaf3ff',r=18)+txt(78,605,'历史证据与边界',22,BLUE,700)+textwrap(78,642,c['evidence'],53,23,28,INK)
 return svg(w,h,c['title'],'；'.join(boxes)+'。'+c['evidence'],s)
def link(fromfile,target):
 path,_,fragment=target.partition('#')
 return os.path.relpath(ROOT/path, fromfile.parent).replace(os.sep,'/')+('#'+fragment if fragment else '')
def mdlink(fromfile,label,target):return f'[{label}]({link(fromfile,target)})'
map_labels='节煤合同与动力|炼油整合与反垄断|水力与交流输电|可互换零件与流水线|拉动生产与质量|配送与低价|共享支付规则|跨媒介文化体验|晶体管与长研|低损耗光纤|软件与硬件兼容|独立晶圆代工|EUV精密系统|触屏与应用生态|按需计算服务|搜索与科学AI|生成式AI入口|规模化抗生素|分型与靶向|并行测序'.split('|')
def overview():
 w,h=1440,1040; s=rect(0,0,w,h,WHITE,r=22)+txt(56,63,'图解商业帝国｜20个经典故事',23,BLUE,650)+txt(56,123,'现代生活是怎样被一层层建设出来的？',43,INK,700)+txt(56,168,'上方是相互支撑的工业与信息能力；生命健康是同时发展的平行路径。',25,MUTED)
 for i,p in enumerate(P[:4]):
  title,sub,_,start,end,color=p;x=56+i*337
  s+=rect(x,220,310,520,PAPER,r=20)+txt(x+22,268,title,26,color,700)+textwrap(x+22,311,sub,10,22,28,MUTED)
  for j,c in enumerate(chapters[start-1:end]):
   y=386+j*64
   s+=circle(x+31,y-5,7,color,color)+txt(x+49,y,c['short'],23,INK,650)+textwrap(x+49,y+26,map_labels[c['number']-1],13,18,21,MUTED)
  if i<3:s+=line(x+310,480,x+334,480,BLUE,3,True)
 s+=rect(56,769,1320,173,'#eaf5ef',r=20)+txt(79,808,'生命健康｜平行演进',26,'#287946',700)
 for i,c in enumerate(chapters[17:]):
  x=80+i*429;s+=txt(x,851,c['short'],25,INK,650)+textwrap(x,883,map_labels[c['number']-1],18,22,25,MUTED)
  if i<2:s+=line(x+360,851,x+408,851,BLUE,3,True)
 s+=txt(56,992,'路线按能力与阅读顺序组织，不是严格年代序列，也不是企业间的供应合同。',22,MUTED)
 return svg(w,h,'商业文明的五条阅读路线','；'.join(p[0] for p in P),s)
chapters=[]
# The second editorial pass separates documented decisions from reader-facing alternatives.
LABS={}
for block in (DIR/'decision-labs.txt').read_text().strip().split('\n@@\n'):
 parts=[line for line in block.splitlines() if line and not line.startswith('# ')]
 n,q=parts[0].split('|',1)
 assert len(parts)>=7
 LABS[int(n)]=dict(question=q,optionA=parts[1],actual=parts[2],conditions=parts[3],evidence=parts[4],counterfactual=parts[5],
  sources=[dict(label=x.split('|',1)[0],url=x.split('|',1)[1]) for x in parts[6:]])
assert set(LABS)==set(range(1,21))
THREADS={}
for thread_line in (DIR/'narrative-threads.txt').read_text().splitlines():
 if not thread_line or thread_line.startswith('#'): continue
 num,lens,bridge=thread_line.split('|',2)
 THREADS[int(num)]=dict(lens=lens,bridge=bridge)
assert sorted(THREADS)==list(range(1,21))
SCENE_OVERRIDES={
 11:dict(sceneImage=REL+'scenes/11-ibm-system360.jpg',sceneKind='原创历史场景复原',sceneCaption='1964年System/360时期的企业计算机房与工程团队：不同规模的大型机柜、磁带、穿孔卡和兼容设计草图。艺术复原设想，非真实会议、人物肖像或产品档案照片，机柜为时代风格示意。',sceneSource='https://www.ibm.com/history/system-360',sceneLicense='本项目新增AI辅助原创插画，非历史照片'),
 20:dict(sceneImage=REL+'scenes/20-illumina-solexa.jpg',sceneKind='原创历史场景复原',sceneCaption='2007年Illumina与Solexa技术结合的实验室情景，圣迭戈与英国剑桥为合成背景。仪器、科研人员和并行荧光读数为原创科学插画，非同一地点、特定机型或真实实验数据。',sceneSource='https://investor.illumina.com/static-files/b4d6ea1d-2e57-4edf-a506-0d6ec28a74a1',sceneLicense='本项目新增AI辅助原创插画，非历史照片')
}
spreads=generate_spreads()
raw=(DIR/'stories.txt').read_text()
raw='\n'.join(l for l in raw.splitlines() if not l.startswith('# '))
shorts='博尔顿与瓦特|标准石油|西屋电气|福特|丰田|沃尔玛|Visa|迪士尼|贝尔系统|康宁|IBM|台积电|ASML|苹果|亚马逊 AWS|Google / DeepMind|OpenAI|辉瑞|罗氏 / 基因泰克|因美纳'.split('|')
for block in raw.strip().split('\n@@\n'):
 fields=block.strip().split('\n\n'); assert len(fields)==10
 header,opening=fields[0].split('\n',1); num,slug,title,year=header.split('|');n=int(num)
 constraint,choice,impact,risk,principle,question,nodes,evidence,refs=fields[1:]
 scene=S[slug]; rank=R[slug]; c=dict(number=n,slug=slug,short=shorts[n-1],company=rank['name'],title=title,year=year,
  opening=opening,constraint=constraint,choice=choice,impact=impact,risk=risk,principle=principle,question=question,nodes=nodes.split('|'),evidence=evidence,
  sceneImage=scene['sceneImage'],sceneKind=scene['sceneKind'],sceneCaption=scene['sceneCaption'],sceneSource=scene['sceneSource'],sceneLicense=scene['sceneLicense'],
  sourceLinks=[dict(label=l.split('|',1)[0],url=l.split('|',1)[1]) for l in refs.splitlines()],path=REL+f'{num}-{slug}.md',diagram=REL+f'figures/{num}-{slug}.svg',profile=rank['path'],family=rank['selectionFamilyLabel'])
 assert (c['number'],len(c['nodes']))==(len(chapters)+1,4) and rank['featured']
 c['archive']=rank['currentPath'];c['products']=F.get(slug,{}).get('products','');c['culture']=F.get(slug,{}).get('culture','');c['pay']=F.get(slug,{}).get('pay',''); c['rankDetail']=rank['detailPath']
 if not c['products']:
  ext=next((q for q in D['portfolio']['extensions'] if q['slug']==slug),{});c['products']=ext.get('productPath',''); c['culture']=ext.get('culture','');c['pay']=ext.get('pay','')
 c.update(SCENE_OVERRIDES.get(n,{})); c['lab']=LABS[n]; c.update(THREADS[n])
 chapters.append(c)
assert len(chapters)==20
assert len({c['family'] for c in chapters})==10
for i,c in enumerate(chapters):
 p=ROOT/c['path']; n=c['number']; s=f"# {n:02d}｜{c['title']}\n\n**{c['company']} · {c['year']}**\n\n[返回全书阅读版](../../../BOOK.md) · "+mdlink(p,'完整企业档案',c['profile'])+"\n\n"
 s+=f"![{c['sceneKind']}：{c['short']}]({link(p,c['sceneImage'])})\n\n> {c['sceneKind']}：{c['sceneCaption']} [场景依据]({c['sceneSource']}) · {c['sceneLicense']} · [全书图片许可](../../../credits.md)。\n\n"
 s+='**从今天的生活想起：** '+c['lens']+'\n\n'+c['opening']+'\n\n## 当时有什么难题？\n\n'+c['constraint']+'\n\n## 为什么选择这条路？怎样一步一步做成产品？\n\n'+c['choice']+'\n\n'
 s+=f"![{c['short']}商业机制：{'；'.join(c['nodes'])}]({link(p,c['diagram'])})\n\n**读图：** "+' → '.join(c['nodes'])+'。\n\n**可核验证据：** '+c['evidence']+'\n\n'
 if n==16:
  spot=next(q for q in D['selection']['spotlights'] if q['slug']=='02-google')
  s+=f"![AlphaFold 3研究场景复原]({link(p,spot['sceneImage'])})\n\n> {spot['sceneCaption']} [依据]({spot['sceneSource']})。\n\n"
 lab=c['lab']
 s+='## 历史决策复盘｜'+lab['question']+'\n\n> 备选路径是基于当时条件构造的教学反事实，不冒充董事会记录、创始人心理或真实对话。\n\n'
 s+='**备选路线 A：** '+lab['optionA']+'\n\n**实际路线 B：** '+lab['actual']+'\n\n**成立条件：** '+lab['conditions']+'\n\n**可核验的历史结果：** '+lab['evidence']+'\n\n**如果换一条路，如何检验？** '+lab['counterfactual']+'\n\n'
 s+='**决策复盘依据：** '+' · '.join(f"[{ref['label']}]({ref['url']})" for ref in lab['sources'])+'。\n\n'
 s+='## 它改变了谁的生活？\n\n'+c['impact']+'\n\n## 反面案例与边界\n\n'+c['risk']+'\n\n## 可迁移的商业规律\n\n**'+c['principle']+'**\n\n## 读者思考\n\n'+c['question']+'\n\n'
 s+='## 证据与延伸阅读\n\n'
 for ref in c['sourceLinks']:s+=f"- [{ref['label']}]({ref['url']})。\n"
 s+=f"- [原企业研究依据]({R[c['slug']]['source']})，用于历史交叉核对。\n"
 s+='\n'+ ' · '.join(mdlink(p,label,c[k]) for label,k in [('企业与创始人','profile'),('产品成长史','products'),('员工文化','culture'),('薪酬晋升','pay'),('动态经营档','archive'),('影响力排名与反例','rankDetail')] if c[k])+'。\n\n'
 s+='> 阅读版将已发生的历史事实、机制解释与未来可能性分开。原始财务、市场和薪酬资料作为可更新研究档案，不因为本章的叙事改写而自动变更。\n\n'
 if n in {3,8,13,17,20}:
  spread=next(x for x in spreads if n==x['chapterNumbers'][-1])
  s+='**读完本篇：** '+mdlink(p,spread['title'],spread['path'])+' · '+mdlink(p,'匿名自测',REL+'reader-lab.md')+'。\n\n'
 s+='## 故事的下一站\n\n'+c['bridge']+'\n\n'
 s+=' | '.join(([mdlink(p,'← 上一章',chapters[i-1]['path'])] if i else ['[← 全书目录](../../../BOOK.md)'])+([mdlink(p,'下一章 →',chapters[i+1]['path'])] if i<19 else ['[→ 全书规律与结语](../../../BOOK.md#conclusion)']))+'\n'
 p.write_text(s)
 fig=ROOT/c['diagram'];fig.parent.mkdir(exist_ok=True,parents=True);fig.write_text(mechanism(c))
(DIR/'figures/overview.svg').write_text(overview())
edition={'title':'经典阅读版｜20个改变生活的故事','path':'BOOK.md','diagram':REL+'figures/overview.svg','parts':[], 'count':20,'featuredCount':63,'decisionLabCount':20,'spreads':spreads,'readerLab':REL+'reader-lab.md','glossary':REL+'glossary.md','publication':'PRINT.html','publicationPdf':'business-empires-print.pdf','narrativeThreadCount':20}
for j,(title,sub,description,start,end,color) in enumerate(P):
 edition['parts'].append({'title':title,'theme':sub,'description':description,'spread':spreads[j],'chapters':[{k:c[k] for k in ('number','slug','short','title','year','principle','sceneImage','sceneKind','sceneCaption','sceneSource','sceneLicense','path','diagram','family')} for c in chapters[start-1:end]]})
(DIR/'book.json').write_text(json.dumps(edition,ensure_ascii=False,indent=2)+'\n')
book=ROOT/'RESEARCH.md'  # BOOK.md is the hand-edited narrative.
s="""# 图解商业帝国｜研究资料册

[返回人物故事版](BOOK.md) · [读故事版 PDF](https://zgpeace.github.io/business-empires/business-empires-stories.pdf)

**从一个普通人的生活出发，看看谁让他第一次买得起、用得上、信得过原本没有的东西。**

商业有潜力把分散的优势组织成共同价值，却不是天然的善良。发明、资本、劳动、规则、竞争与公共研究共同推动进步；谁获益、谁承担代价，也是真实商业故事的一部分。

[300页资料册（连续阅读与打印）](https://zgpeace.github.io/business-empires/PRINT.html) · [下载B5排版PDF](https://zgpeace.github.io/business-empires/business-empires-print.pdf) · [300页编辑说明](history/civilization/book/expanded-edition.md) · [在线阅读](https://zgpeace.github.io/business-empires/#book-edition) · [全部63家精选](README.md) · [91家排序及理由](history/civilization/impact-ranking.md) · [编写与验收标准](history/civilization/book/editorial-standard.md) · [读者试读与练习](history/civilization/book/reader-lab.md) · [术语手册](history/civilization/book/glossary.md)

**V6.1 精修读本：** [20个历史分水岭](history/civilization/book/turning-points.md) · [18张宽幅产品图解](history/civilization/book/wide-product-atlas.md) · [八条可验证的商业规律](history/civilization/book/business-laws.md) · [编辑验收](history/civilization/book/edition-61.md)。300页与63家范围不变。

**完整读本（V6.0）：** 23个商业史转折、20章深读、60项独立产品故事、另外43家企业图文档案，并串联产业生态、反例与生活影响。经典20篇仍提供快速阅读入口；财务与薪酬采用原研究的日期与口径。

## 序章｜陌生人怎样学会合作

[五千年商业文明：泥板、古埃及、货币、信用、宗教改革、融资、战争与重建](BUSINESS-CIVILIZATION.md) · [写作序言：商业发展与社会净价值](PREFACE.md)

货币使交换不必恰好找到互有所需的两个人，金融使大项目能够集资；战争与制度破坏又会让已经建立的网络失效。现代企业不是凭空诞生的，先有可积累的知识、规则、信任、道路、劳动分工与资本。

![商业文明的五条能力演进路线](history/civilization/book/figures/overview.svg)

**贯穿全书的一日生活线索：** 清晨的早餐与电灯、出门坐车和支付、用手机学习和工作、生病时获得可靠的医疗。每章从一种熟悉的体验切入，结尾接到下一个历史难题。跨章接力是理解机制的线索，不是声称所有企业之间存在供应合同。

**如何读这本书：** 只读20个故事，就能了解工业化、消费与支付、计算通信、AI以及生命科学的关键机制。若想继续研究，则从每章进入原有企业、创始人、产品、文化、薪酬和财务资料。20篇是编辑选择，不是新排名；覆盖十个入选类别、时间和问题的多样性，其余43家精选与28家推荐不删。医学路线与数字技术并行，篇章顺序不代表严格年表或单一因果。

"""
for j,(title,sub,description,start,end,color) in enumerate(P,1):
 s+=f'## 第{j}篇｜{title}\n\n{description}\n\n'
 # lead picture, with provenance and no duplicate all twenty full images on index
 lead=chapters[start-1];s+=f"![{lead['short']}：{lead['sceneKind']}]({lead['sceneImage']})\n\n> {lead['sceneCaption']} [场景依据]({lead['sceneSource']})。\n\n"
 for c in chapters[start-1:end]:
  s+=f"- **[{c['number']:02d}｜{c['title']}]({c['path']})** — {c['short']} · {c['year']}。{c['principle']}\n"
 sp=spreads[j-1]
 s+='\n**篇末大图：** ['+sp['title']+']('+sp['path']+')\n\n!['+sp['theme']+']('+sp['diagram']+')\n\n'
 if j<5:s+='**接下来：** '+P[j][2]+'\n\n'
s+="""
## 六条可迁移的商业规律

| 规律 | 正面案例 | 需要追问的反例或限制 |
|---|---|---|
| 发明必须变成稳定交付的产品 | 瓦特、辉瑞、罗氏 | 实验室成功并不保证可规模生产、安全或临床效果 |
| 分工降低固定成本及重复劳动 | 福特、丰田、台积电、AWS | 人的尊严、供应中断、依赖和退出成本 |
| 网络与标准让陌生人协作 | 西屋、Visa、IBM、康宁 | 系统故障扩散、市场入口滥用、兼容包袱 |
| 数据与反馈能提高决策质量 | 沃尔玛、谷歌、OpenAI | 偏差、监控、错误输出、指标替代真正目标 |
| 品牌把一次交易变成长期体验 | 迪士尼、苹果 | 知识产权边界、平台控制、文化劳动 |
| 创新收益只有跨过验证关口才成立 | 贝尔、ASML、Illumina、AlphaFold | 技术与临床指标不能混用，早期前景不等于实现的福利 |

## 同一本书的反面证据

这不是胜利者的传记合集。每篇都给出竞争方案、社会代价和证据限制；以下四个相反方向放在一起看。

- [标准石油](history/civilization/book/02-56-standard-oil.md)：降本之外的排挤竞争，1911年判决是历史证据。
- [福特](history/civilization/book/04-59-ford.md) 与 [丰田](history/civilization/book/05-67-toyota.md)：高效率如果损害劳动者、忽略韧性，就不完整。
- [辉瑞](history/civilization/book/18-pfizer.md) 与 [罗氏](history/civilization/book/19-roche.md)：沙利度胺与泰诺产品安全两例不是这两家企业造成；是对药品商业化与治理的独立检验。
- [谷歌](history/civilization/book/16-02-google.md) 与 [OpenAI](history/civilization/book/17-52-openai.md)：预测与答案都不是证据终点；长期影响存在不确定性。

<a name="conclusion"></a>
## 结语｜商业值得尊敬，前提是它创造净价值

问同一个简单问题：如果这家公司或产品不存在，生活会怎样？哪些变化可以归功于它，哪些也可能由竞争者、公共研究、政府或社会制度完成？利润既可能奖励价值创造，也可能来自稀缺控制、风险外推或信息不对称。检验人类福祉不能仅靠利润、规模、市值或奢侈品拥有率。

从[63家精选档案](README.md)找到更多独立样本，从[技术演进和产业链图谱](VISUAL-ATLAS.md)理解互相依赖的能力。纸书讲长期规律，网站维护动态经营证据。**没有预测十年销量的确定公式**；现在可以用[读者试读工作坊](history/civilization/book/reader-lab.md)独立测试理解，按匿名结果迭代。20个决策复盘明确区分真实选择与教学备选路径；五个篇末大图连接证据、不把不同单位的数字混为一谈。尚未开展真实读者盲测，不以自己的评分预测销量。
"""
book.write_text(s)
print(f'Generated {len(chapters)} chapters, 26 diagrams, 20 decision labs, RESEARCH.md and chapter index; unchanged {D["selection"]["count"]} featured objects')
