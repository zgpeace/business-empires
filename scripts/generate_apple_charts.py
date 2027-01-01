#!/usr/bin/env python3
"""Regenerate the civilization chapter's 5 editorial plates from cited facts.

SVG is the editable master; the original JPEG filenames are retained for
backward-compatible Markdown, gallery and mobile links. Requires Inkscape and
ImageMagick only for JPEG export. Photographs/scene illustrations are unchanged.
"""
from pathlib import Path
from xml.sax.saxutils import escape
import subprocess, tempfile
from apple_diagrams import FONT, PAPER, INK, MUTED, LINE, BLUE, VERSION
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'history/civilization/origins-images'
W=1600; WHITE='#ffffff'; GREEN='#287946'; RED='#bd4349'; SOFT='#e8e8ed'; PALE='#d8e8fa'; DARK='#515154'
class Plate:
 def __init__(self,h,title,sub,desc=None):
  self.h=h
  self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {h}" width="{W}" height="{h}" role="img" aria-labelledby="title desc" font-family="{FONT}" data-visual-system="{VERSION}"><title id="title">{escape(title)}</title><desc id="desc">{escape(desc or sub)}</desc>']
  self.rect(0,0,W,h,PAPER,0);self.text(62,81,title,49,INK,700);self.text(64,129,sub,27,MUTED)
 def rect(self,x,y,w,h,c=WHITE,r=24,stroke='none',sw=1):
  self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" stroke="{stroke}" stroke-width="{sw}"/>')
 def text(self,x,y,t,sz=27,c=INK,weight=400,anchor='start'):
  self.parts.append(f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(t))}</text>')
 def line(self,x,y,x2,y2,c=LINE,sw=2):
  self.parts.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>')
 def arrow(self,x,y,x2,y2,c=BLUE,sw=4):
  self.line(x,y,x2,y2,c,sw)
  self.parts.append(f'<path d="M {x2-12} {y2-9} L {x2} {y2} L {x2-12} {y2+9}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
 def image(self,name,x,y,w,h):
  idx=len(self.parts);self.parts.append(f'<defs><clipPath id="photo{idx}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16"/></clipPath></defs><image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{escape(name)}" preserveAspectRatio="xMidYMid slice" clip-path="url(#photo{idx})"/>')
 def foot(self,lines):
  y=self.h-34-(len(lines)-1)*32
  for l in lines:
   self.text(64,y,l,22,MUTED);y+=32
 def save(self,name):
  path=OUT/(name+'.svg')
  path.write_text('\n'.join(self.parts)+'</svg>\n',encoding='utf-8')
  with tempfile.TemporaryDirectory() as tmp:
   png=Path(tmp)/'figure.png'
   subprocess.run(['inkscape',str(path),'--export-type=png','--export-filename='+str(png)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
   subprocess.run(['magick',str(png),'-strip','-quality','92','-sampling-factor','4:4:4',str(OUT/(name+'.jpg'))],check=True)

# 1. Findex. Actual values; equal-width categorical columns, full 0–100% scale.
p=Plate(850,'更多人拥有金融账户','全球成年人｜银行、类似金融机构或移动货币账户拥有率',
        '2011年51%，2021年74%，2024年79%，提高28个百分点；仍有约21%无此类账户。来源：世界银行 Global Findex 2025。')
p.rect(60,168,425,540);p.rect(509,168,1031,540)
p.text(96,224,'2024 年',28,MUTED,600)
p.text(94,356,'79%',116,BLUE,700)
p.text(99,406,'全球成年人拥有账户',29,INK,600)
p.line(96,454,448,454)
p.text(96,513,'+28',64,INK,700);p.text(255,512,'个百分点',28,DARK,500)
p.text(99,551,'与 2011 年相比',25,MUTED)
p.text(98,635,'仍约 21% 没有账户',29,DARK,600)
p.text(551,225,'拥有率变化',32,INK,600)
p.text(1496,225,'单位：%',23,MUTED,400,'end')
left=630;right=1492;base=634;top=274
for tick in [0,25,50,75,100]:
 y=base-(base-top)*tick/100
 p.line(left,y,right,y,LINE if tick==0 else SOFT,2)
 p.text(left-18,y+7,str(tick),22,MUTED,400,'end')
for year,v,c,x in [('2011',51,'#aec9e9',770),('2021',74,'#83b1e9',1050),('2024',79,BLUE,1330)]:
 y=base-(base-top)*v/100
 p.rect(x-83,y,166,base-y,c,9)
 p.text(x,y-14,f'{v}%',39,INK,700,'middle')
 p.text(x,base+44,year,27,DARK,600,'middle')
p.foot(['来源：世界银行 Global Findex 2025（调查年份 2011、2021、2024）。',
        '账户拥有率不等于数字支付使用率或财富水平；此图使用零基线。'])
p.save('money-inclusion')

# 2. War-era evidence. Distinct units and chart scales on separate white plates.
p=Plate(875,'世界大战与战间期：贸易何以倒退','贸易联系收缩，与价格和交易额变化是两个不同的观察口径')
for x in [60,814]:p.rect(x,168,726,555)
def bars(x,title,unit,vals,years,maximum,ticks,suffix,callout):
 p.text(x+34,222,title,32,INK,600);p.text(x+34,263,unit,25,MUTED)
 left=x+100;right=x+681;top=324;base=607
 for tick in ticks:
  y=base-(base-top)*tick/maximum
  p.line(left,y,right,y,LINE if tick==0 else SOFT,2)
  p.text(left-15,y+7,str(tick),22,MUTED,400,'end')
 for i,(v,yr) in enumerate(zip(vals,years)):
  xx=left+145+i*270;y=base-(base-top)*v/maximum
  p.rect(xx-74,y,148,base-y,BLUE if i==0 else RED,8)
  p.text(xx,y-12,f'{v}{suffix}',37,INK,700,'middle')
  p.text(xx,base+43,yr,26,DARK,600,'middle')
 p.text(x+34,695,callout,26,RED,600)
bars(60,'全球贸易 / 世界 GDP','近似比重（%）｜IMF 2009 综述',[22,16],['1914','1929'],25,list(range(0,26,5)),'%','约下降 6 个百分点，不是贸易量下降 6%。')
bars(814,'全球贸易的黄金价值','指数（1929 年 = 100）｜IMF 历史资料',[100,37],['1929','1932'],100,[0,25,50,75,100],'','下降 63%，并非实际贸易数量的降幅。')
p.foot(['来源：IMF 2009 综述及 IMF 历史资料；两种口径不共用刻度，指数换算见序章。',
        '一战、战后恢复困难、大萧条与保护主义相互叠加；不可将全部变化归因于单一战争。'])
p.save('war-trade-evidence')

# 3. An accurate flow and balance-sheet teaching example.
p=Plate(1310,'一笔钱，怎样在现实商业中运转？','同样是 10 元早餐：支付转移已有购买力；贷款同时新增存款与债务。')
p.rect(60,168,1480,443)
p.text(94,227,'支付',38,INK,700);p.text(243,227,'转移已有的购买力',27,MUTED)
p.text(96,285,'现金',27,BLUE,600)
p.text(96,332,'顾客少 10 元现金',31,INK,600);p.arrow(490,322,1060,322)
p.text(1100,332,'商家收到 10 元',31,INK,600)
p.line(94,376,1506,376)
p.text(96,426,'扫码或刷卡 · 同银行即时到账示例',27,BLUE,600)
for x,lab,delta,col in [(94,'顾客的银行存款','−10 元',RED),(1012,'商家的银行存款','+10 元',GREEN)]:
 p.rect(x,456,494,120,PAPER,16);p.text(x+24,495,lab,26,DARK);p.text(x+24,549,delta,42,col,700)
p.arrow(627,522,969,522);p.text(798,497,'支付指令 → 转账',23,MUTED,400,'middle')
p.rect(60,635,1480,479)
p.text(94,695,'贷款',38,INK,700);p.text(243,695,'发放 100 元贷款：银行和借款人的资产、负债变化',27,MUTED)
p.text(96,755,'简化资产负债表',26,DARK)
for x,lab,asset,debt in [(94,'银行','贷款资产 +100 元','存款负债 +100 元'),(814,'借款人','存款资产 +100 元','贷款债务 +100 元')]:
 p.rect(x,783,692,267,PAPER,18)
 p.text(x+28,835,lab,31,INK,700);p.line(x+28,861,x+664,861)
 p.text(x+28,912,'资产增加',25,MUTED);p.text(x+365,912,'负债增加',25,MUTED)
 p.text(x+28,973,asset,29,GREEN,700);p.text(x+365,973,debt,29,RED,700)
p.text(64,1172,'支付不等于造钱；贷款不等于创造净财富。',30,INK,600)
p.foot(['教学简化：忽略手续费、结算延迟和跨行清算。银行仍受资本、流动性、监管和信用风险约束。',
        '来源：英格兰银行《Money creation in the modern economy》（2014），详细机制见序章。'])
p.save('money-mechanism')

def photo_grid(name,title,sub,rows,bottom,foot):
 p=Plate(1320,title,sub)
 for i,(img,tag,year,label,desc,c) in enumerate(rows):
  x=60+(i%3)*500;y=164+(i//3)*443
  p.rect(x,y,480,423);p.image(img,x+12,y+12,456,230)
  p.text(x+24,y+279,year,22,c,600)
  p.text(x+24,y+321,label,31,INK,700)
  p.text(x+456,y+278,tag,21,MUTED,500,'end')
  # Preserve meaning in two deliberate lines, never draw over photo.
  for j,line in enumerate(desc):p.text(x+24,y+360+j*30,line,23,DARK)
 p.rect(60,1065,1480,146)
 for j,(label,detail,c) in enumerate(bottom):
  x=91+j*500
  p.text(x,1115,label,28,c,700);p.text(x,1160,detail,24,DARK)
  if j<2:p.line(x+459,1091,x+459,1184)
 p.foot(foot);p.save(name)

photo_grid('money-evolution','货币的五千年：降低陌生人交易的成本','六次代表性变化，每一次都回答一个商业难题；不同货币形态长期并存。',[
 ('money-account-scene.jpg','计量和记债','约前3100—2900年','泥板与大麦',['记录价格和债务；','铸币并非商业的起点。'],BLUE),
 ('money-coin-scene.jpg','标准化','约前7—6世纪','吕底亚与中国铸币',['印记与规格降低部分','称量、识别的成本。'],BLUE),
 ('money-paper-scene.jpg','轻便携带','1023—1024年','北宋交子',['保管铁钱、纸上凭证','与官方纸币。'],BLUE),
 ('money-bank-scene.jpg','可流通信用','1661年；1694年','欧洲银行券',['使用付款承诺进行交易，','同时有挤兑风险。'],BLUE),
 ('money-fiat-scene.jpg','制度与信用','1931—1971年等','从金本位到法币',['不靠固定黄金兑换，','仍须维护购买力。'],BLUE),
 ('money-digital-scene.jpg','高效结算','20世纪后半叶至今','电子与数字支付',['存款、支付渠道与','数字资产不能混同。'],BLUE)],
 [('交换媒介','购买别人提供的东西',BLUE),('计价单位','让商品价格可以比较',BLUE),('价值储藏','今天赚的钱留到以后用',BLUE)],
 ['六幅原创历史场景复原（不是历史照片）。年代是代表性证据，非全球单一起源；史料见序章。'])
photo_grid('civilization-resilience','商业文明：建设、断裂与重建','跨越四千年：繁荣不是理所当然，也不会自动持续。',[
 ('mesopotamia-scene.jpg','建立信用','约前2000—1800年','美索不达米亚',['泥板记录借贷与契约，','陌生人也能交易。'],BLUE),
 ('egypt-scene.jpg','扩大分工','约前15世纪','古埃及',['粮食、船只、仓储、','海外采购组成网络。'],BLUE),
 ('bronze-scene.jpg','网络断裂','约前1200年','青铜时代',['战争、饥荒和商路中断，','原料难以抵达。'],RED),
 ('rome-scene.jpg','部分地区倒退','5—6世纪','西罗马衰退',['远方市场萎缩；日用品的','品质和种类可能下降。'],RED),
 ('ww1-scene.jpg','跨国合作受阻','1914—1918年','第一次世界大战',['航运、资金和订单受阻，','危机叠加。'],RED),
 ('ww2-scene.jpg','毁损之后重建','1939—1948年','二战与战后重建',['恢复支付、运输、融资','与通商规则。'],BLUE)],
 [('建设的条件','安全 · 信用 · 分工 · 交通',BLUE),('损毁的机制','暴力 · 违约 · 网络断裂',RED),('修复的选择','和平 · 制度 · 投资',BLUE)],
 ['六幅原创历史复原（非真实照片）。连接历史观察和教学机制，不是单线因果；资料见序章。'])
