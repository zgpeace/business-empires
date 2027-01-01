#!/usr/bin/env python3
"""V3.9 illustrated evidence and mechanisms; source assets are local and credited.
Requires Inkscape and ImageMagick; reuses V3.8 layout/raster/animation helpers."""
from pathlib import Path
import argparse,json,tempfile,sys
from concurrent.futures import ThreadPoolExecutor
import generate_visuals_v38 as previous
from generate_visuals_v38 import SVG, W, INK, MUTED, LINE, BG, wrap
ROOT=Path(__file__).resolve().parents[1]; previous.ROOT=ROOT
VBASE='history/civilization/visuals-v39/'
MANIFEST=ROOT/'history/civilization/visual-upgrades-v39.json'
prior_path=previous.path
def path(pic):
    if pic.startswith('new:'):return ROOT/VBASE/'scenes'/(pic[4:]+'.jpg')
    if pic.startswith('classic:'):return ROOT/'history/civilization/deep/classic-illustrations'/pic[8:]
    return prior_path(pic)
previous.path=path
def plate(d,h):
    s=SVG(h,d['accent'],d['title'],d['subtitle']+'；'+d['note']);s.header(d);return s
def foot(s,d):
    s.line(46,s.h-91,W-46,s.h-91,LINE,2)
    s.para(48,s.h-56,d['note'],W-96,20,MUTED,lh=25,maxlines=2)
    s.text(W-48,s.h-13,'图解商业帝国 · 原创编辑图解／场景示意；档案及统计出处见正文',16,'#738185',anchor='end')
def item(s,p,x,y,w,ph,bodyfont=23):
    contain='archive' in p['pic']
    s.image(p['pic'],x,y,w,ph,contain)
    s.para(x,y+ph+30,p['tag'],w,20,s.accent,True,lh=24,maxlines=1)
    s.para(x,y+ph+70,p['title'],w,30,INK,True,lh=35,maxlines=2)
    lines=wrap(p['title'],w/30*.93)
    offset=36 if len(lines)>1 else 0
    s.para(x,y+ph+110+offset,p['body'],w,bodyfont,MUTED,lh=int(bodyfont*1.35),maxlines=4)
def grid(d):
    h=1165;s=plate(d,h);n=len(d['panels']);rows=[d['panels'][:2],d['panels'][2:]];targets=[]
    for iy,row in enumerate(rows):
        y=148+iy*440;gap=35;pw=(W-96-gap*(len(row)-1))/len(row)
        for i,p in enumerate(row):
            x=48+i*(pw+gap);item(s,p,x,y,pw,210,23);targets.append((x,y,pw,210))
        if not iy:s.line(48,566,W-48,566,LINE,2)
    foot(s,d);return s.done(),h,targets
def triplet(d):
    # Tall, full-width photographs directly illustrating each stage. Labels are below, not above photographs.
    h=840;s=plate(d,h);gap=46;pw=(W-96-gap*2)/3;targets=[]
    for i,p in enumerate(d['panels']):
        x=48+i*(pw+gap);item(s,p,x,148,pw,295,24);targets.append((x,148,pw,295))
        if i<2 and d['id']!='aws-mechanism':
            s.circle(x+pw+gap/2,148+147,20,BG)
            s.arrow(x+pw+5,148+147,x+pw+gap-5,148+147,width=3.5)
    if d['id']=='aws-mechanism':
        s.text(720,705,'三种独立服务 · 根据应用的真实需求组合使用',23,d['accent'],True,'middle')
    foot(s,d);return s.done(),h,targets
def exchange(d):
    h=920;s=plate(d,h);gap=35;pw=(W-96-gap*3)/4;targets=[]
    for i,p in enumerate(d['panels']):
        x=48+i*(pw+gap);item(s,p,x,150,pw,235,23);targets.append((x,150,pw,235))
        if i<3:
            s.circle(x+pw+gap/2,267,16,BG)
            s.arrow(x+pw+3,267,x+pw+gap-3,267,width=3)
    if d['id']=='cooperation':
        s.path(f'M {W-86} 630 V 685 H 86 V 630',d['accent'],3)
        s.arrow(86,670,86,630,d['accent'],3)
        s.rect(425,654,590,62,BG,r=12)
        s.text(720,692,'有真实需求，才可能形成下一轮价值创造',25,d['accent'],True,'middle')
        s.text(720,774,'价值 ≠ 营收：交易是否让参与者与其他人真正受益？',27,INK,True,'middle')
    else:
        s.path(f'M {W-86} 630 V 685 H 86 V 630',d['accent'],3)
        s.arrow(86,670,86,630,d['accent'],3)
        s.rect(425,654,590,62,BG,r=12)
        s.text(720,692,'任一关不达标，回到前一步或停止',25,d['accent'],True,'middle')
        s.text(720,774,'验证不是事后辩解，而是在扩大规模之前的必要投入。',26,INK,True,'middle')
    foot(s,d);return s.done(),h,targets
def japan(d):
    h=1440;s=plate(d,h)
    gap=35;pw=(W-96-gap*2)/3
    for i,p in enumerate(d['panels'][:3]):
        x=48+i*(pw+gap)
        item(s,p,x,148,pw,245,23)
        if i<2:
            s.arrow(x+pw+5,270,x+pw+gap-5,270,d['accent'],3)
    s.line(48,566,W-48,566,LINE,2)
    s.text(48,613,'耐用品从少数家庭走向普及',32,INK,True)
    s.text(W-48,613,'家庭普及率 · 统一 0–100% 刻度',22,MUTED,False,'end')
    values=[('电冰箱','1957',2.8,'1980',99.1),('洗衣机','1957',20.0,'1980',98.8),('彩色电视','1970',26.3,'1980',98.2)]
    for i,(label,y1,v1,y2,v2) in enumerate(values):
        x=48+i*(pw+gap); y=658;barx=x+87;barw=pw-185
        s.text(x,y,label,28,INK,True)
        for j,(year,v,col) in enumerate([(y1,v1,'#afbec0'),(y2,v2,'#23796b')]):
            yy=y+30+j*55
            s.text(x,yy+26,year,22,MUTED,j==1)
            s.rect(barx,yy,barw,30,'#e3e8e5',r=5)
            s.rect(barx,yy,barw*v/100,30,col,r=5)
            s.text(x+pw-2,yy+26,f'{v:.1f}%',24,INK,j==1,'end')
    s.line(48,827,W-48,827,LINE,2)
    s.text(48,874,'1980–1990：改善不仅仅是购买商品',32,INK,True)
    s.image('new:japan-street',48,906,510,338)
    s.text(48,1281,'日常出行与医疗服务 · 原创时代场景',20,MUTED)
    x=606; 
    s.text(x,933,'实际人均GDP',26,INK,True)
    s.text(x,1003,'100',49,'#385d77',True);s.arrow(x+155,987,x+253,987,'#385d77',4)
    s.text(x+286,1003,'147.4',49,'#257668',True);s.text(x+520,998,'+47.4%',33,'#257668',True)
    s.text(x,1039,'1980=100（不变价人均产出指数，并非家庭收入）',22,MUTED)
    s.line(x,1063,W-48,1063,LINE,2)
    s.text(x,1108,'婴儿死亡率（每千名活产婴儿）',26,INK,True)
    s.text(x,1178,'7.4',49,'#385d77',True);s.arrow(x+155,1162,x+253,1162,'#385d77',4)
    s.text(x+286,1178,'4.6',49,'#257668',True);s.text(x+520,1173,'−37.8%',33,'#257668',True)
    s.para(x,1220,'医疗、公共卫生、安全监管和社会保障也创造健康。相关变化不是企业收入的单独因果证明。',W-48-x,23,MUTED,lh=28,maxlines=3)
    foot(s,d);return s.done(),h,[]
def generate(d):
    with tempfile.TemporaryDirectory(prefix='empires-v39-') as work:
        tmp=Path(work)
        kind=d['type']
        if kind=='japan': svg,h,t=japan(d)
        elif kind=='grid':svg,h,t=grid(d)
        elif kind=='exchange':svg,h,t=exchange(d)
        else:svg,h,t=triplet(d)
        png=previous.raster(svg,d,tmp)
        if d['animation']:previous.animation(d,png,h,t,tmp)
    print(d['id'],(ROOT/d['poster']).stat().st_size,(ROOT/d['animation']).stat().st_size if d['animation'] else '',flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('--only',nargs='*');p.add_argument('--jobs',type=int,default=3);a=p.parse_args()
    data=json.loads(MANIFEST.read_text());rows=[r for r in data['diagrams'] if not a.only or r['id'] in a.only]
    with ThreadPoolExecutor(max_workers=a.jobs) as pool:list(pool.map(generate,rows))
if __name__=='__main__':main()
