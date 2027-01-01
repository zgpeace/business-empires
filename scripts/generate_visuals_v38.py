#!/usr/bin/env python3
"""Regenerate V3.8 editorial illustrations and motion diagrams.
Requires Inkscape and ImageMagick 7; uses the source scene JPGs and already-credited
V3.6/V3.7 pictures in the repository. GIFs are deterministic teaching animations
(not historical footage). No model calls or network access required.
"""
from pathlib import Path
from xml.sax.saxutils import escape
from concurrent.futures import ThreadPoolExecutor
import argparse, json, os, subprocess, tempfile, unicodedata, math
from apple_diagrams import normalize_svg, palette, PAPER, INK, MUTED, LINE, FONT, BLUE

ROOT=Path(__file__).resolve().parents[1]
MANIFEST=ROOT/'history/civilization/visual-upgrades.json'
VBASE='history/civilization/visuals-v38/'
W=1440
BG=PAPER; GOLD='#a86100'
def path(pic):
    if pic.startswith('history:'): return ROOT/'history/civilization/deep/scene-images'/pic.split(':',1)[1]
    if pic.startswith('origins:'): return ROOT/'history/civilization/origins-images'/pic.split(':',1)[1]
    return ROOT/(VBASE+'scenes/'+pic+'.jpg')
def count(s): return sum(1 if unicodedata.east_asian_width(c) in 'WFA' else .53 for c in s)
def wrap(s,maxunits):
    lines=[]
    for segment in s.split('\n'):
        cur=''
        for c in segment:
            if cur and count(cur+c)>maxunits and c not in '，。；：、！？）】：,.;':
                lines.append(cur);cur=''
            cur+=c
        if cur: lines.append(cur)
    if len(lines)>1 and count(lines[-1])<3 and len(lines[-2])>5:
        lines[-1]=lines[-2][-3:]+lines[-1];lines[-2]=lines[-2][:-3]
    return lines or ['']
class SVG:
    def __init__(self,h,accent,title,desc):
        self.h=h;self.accent=palette(accent);self.parts=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img"><title>{escape(title)}</title><desc>{escape(desc)}</desc>'];self.idx=0
        self.rect(0,0,W,h,BG)
    def rect(self,x,y,w,h,fill='none',stroke='none',sw=1,r=0):
        self.parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def line(self,x,y,x2,y2,color=LINE,width=3,dash=None):
        self.parts.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"'+(f' stroke-dasharray="{dash}"' if dash else '')+'/>')
    def path(self,d,color=LINE,width=3,fill='none'):
        self.parts.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round"/>')
    def circle(self,x,y,r,fill,stroke='none',sw=1):
        self.parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
    def text(self,x,y,s,sz=24,color=INK,bold=False,anchor='start'):
        self.parts.append(f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{sz}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{color}">{escape(s)}</text>')
    def para(self,x,y,s,width,sz=23,color=MUTED,bold=False,lh=None,maxlines=None):
        # Chinese punctuation stays with prior line; conservative width budget for CJK.
        lines=wrap(s,width/sz*.93); lh=lh or int(sz*1.36)
        if maxlines is not None and len(lines)>maxlines:
            raise ValueError(f'layout overflow {len(lines)}>{maxlines}: {s}')
        for j,l in enumerate(lines): self.text(x,y+j*lh,l,sz,color,bold)
        return len(lines)*lh
    def image(self,pic,x,y,w,h,contain=False):
        p=path(pic)
        if not p.is_file(): raise FileNotFoundError(p)
        self.idx+=1; ident='clip'+str(self.idx)
        self.parts.append(f'<defs><clipPath id="{ident}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="13"/></clipPath></defs>')
        self.rect(x,y,w,h,'#e8e8ed',r=13)
        self.parts.append(f'<image x="{x}" y="{y}" width="{w}" height="{h}" xlink:href="{p.resolve().as_uri()}" preserveAspectRatio="xMidYMid {"meet" if contain else "slice"}" clip-path="url(#{ident})"/>')
    def arrow(self,x,y,x2,y2,c=None,width=4):
        c=c or self.accent; self.line(x,y,x2,y2,c,width)
        angle=math.atan2(y2-y,x2-x);a=13;b=6
        pts=[(x2,y2),(x2-a*math.cos(angle)+b*math.sin(angle),y2-a*math.sin(angle)-b*math.cos(angle)),(x2-a*math.cos(angle)-b*math.sin(angle),y2-a*math.sin(angle)+b*math.cos(angle))]
        self.parts.append('<polygon points="'+' '.join(f'{u:.1f},{v:.1f}' for u,v in pts)+f'" fill="{c}"/>')
    def header(self,d):
        self.text(46,60,d['title'],45,INK,True)
        self.para(48,99,d['subtitle'],W-96,24,MUTED,lh=31,maxlines=2)
    def footer(self,d):
        self.line(46,self.h-87,W-46,self.h-87,LINE,2)
        self.para(48,self.h-57,d['note'],W-96,21,MUTED,lh=27,maxlines=2)
        self.text(W-48,self.h-15,'图解商业帝国 · 原创编辑图解／场景示意；史料及边界见正文',16,'#75858a',anchor='end')
    def done(self):return ''.join(self.parts)+'</svg>'

def render_story(d):
    n=len(d['panels']); h=790
    s=SVG(h,d['accent'],d['title'],d['subtitle']+'；'+d['note']);s.header(d)
    gap=44 if n==3 else 36; x0=48; pw=(W-2*x0-gap*(n-1))/n
    iy=150; ph=291 if n==3 else 267; targets=[]
    for i,p in enumerate(d['panels']):
        x=x0+i*(pw+gap); s.image(p['pic'],x,iy,pw,ph,'archive' in p['pic'])
        # Put all annotations under the scene; no text on uncontrolled image background.
        yy=iy+ph+40
        s.para(x,yy,p['tag'],pw,20,d['accent'],True,lh=25,maxlines=2)
        ttl=yy+61
        s.para(x,ttl,p['title'],pw,29,INK,True,lh=34,maxlines=2)
        s.para(x,ttl+72,p['body'],pw,23,MUTED,lh=29,maxlines=4)
        targets.append((x,iy,pw,ph))
        if i<n-1 and d['type'] not in ('branches','branch3') and not(d['type']=='ai-parallel' and i==1):
            cy=iy+ph/2; s.circle(x+pw+gap/2,cy,19,BG); s.arrow(x+pw+6,cy,x+pw+gap-6,cy,width=3.5)
    if d['type']=='branch3':
        # Two applications rather than an invented sequence.
        for i in (1,2):
            x=x0+i*(pw+gap); s.text(x+pw/2,iy-12,'光的应用分支',18,d['accent'],True,'middle')
    if d['type']=='ai-parallel':
        pos=x0+2*(pw+gap)-gap/2;s.line(pos,iy-5,pos,696,LINE,2,'6 6')
    s.footer(d); return s.done(),h,targets

def render_lanes(d):
    h=1165 if d['id']=='origins' else 1090;s=SVG(h,d['accent'],d['title'],d['subtitle']+'；'+d['note']);s.header(d)
    labels={'origins':['信用与规则','财富伦理','资本与生产'],'tech-overview':['工业能源','数字计算','生命科学'],'industry-overview':['芯片与AI','医药创新','早餐与实体']}[d['id']]
    targets=[]
    for i,lab in enumerate(labels):
        step=301 if d['id']=='origins' else 276;y=142+i*step
        s.rect(44,y,144,261 if d['id']=='origins' else 236,'#e1e9e7',r=12)
        for k,t in enumerate(wrap(lab,5)): s.text(116,y+93+k*34,t,26,d['accent'],True,'middle')
        for j in range(3):
            p=d['panels'][i*3+j];x=215+j*405;pw=366
            s.image(p['pic'],x,y,pw,158,'archive' in p['pic'] or 'accounting-scene' in p['pic'])
            if d['id']=='origins':
                s.text(x,y+182,p['tag'],18,d['accent'],True)
                s.para(x,y+215,p['title'],pw,27,INK,True,lh=31,maxlines=1)
                s.para(x,y+248,p['body'],pw,22,MUTED,lh=27,maxlines=1)
            else:
                s.para(x,y+189,p['title'],pw,27,INK,True,lh=31,maxlines=1)
                s.para(x,y+223,p['body'],pw,22,MUTED,lh=27,maxlines=1)
            targets.append((x,y,pw,158))
            if j<2:
                if d['id']=='tech-overview' and i==2:
                    # Biology is a set of parallel lines, no progression from antibiotics to vaccines.
                    s.line(x+pw+8,y+80,x+pw+31,y+80,LINE,2,'4 5')
                else:s.arrow(x+pw+6,y+80,x+pw+36,y+80,width=3)
        if i<2:s.line(46,y+step-17,W-46,y+step-17,LINE,2)
    s.footer(d);return s.done(),h,targets

def render_overview(d):
    h=1120;s=SVG(h,d['accent'],d['title'],d['subtitle']+'；'+d['note']);s.header(d)
    s.image('hero',48,141,1344,540)
    # Two parallel examples of enabling capabilities; additional links recorded in the chapter.
    # First row three physical capabilities, second row four digital capabilities.
    rows=[([0,1,6],701,'实体与生命'),([2,3,4,5],858,'信息与智能')]
    targets=[]
    for order,row,lab in rows:
        s.text(48,row+29,lab,22,d['accent'],True)
        n=len(order);gap=25;left=216;pw=(W-48-left-gap*(n-1))/n
        for j,i in enumerate(order):
            p=d['panels'][i];x=left+j*(pw+gap);y=row
            s.rect(x,y,pw,112,'white',LINE,1.5,12)
            s.para(x+17,y+31,p['title'],pw-94,24,INK,True,lh=28,maxlines=2)
            s.text(x+pw-13,y+29,p['tag'],20,d['accent'],True,'end')
            s.para(x+17,y+79,p['body'],pw-34,19,MUTED,lh=22,maxlines=2)
            targets.append((x,y,pw,112))
            if j<n-1:s.arrow(x+pw+3,y+55,x+pw+gap-4,y+55,width=2.5)
    s.text(48,843,'电力与材料支撑计算；计算与网络支持制造、医疗等真实服务。',21,d['accent'],True)
    s.footer(d);return s.done(),h,targets

def render_packet(d):
    h=780;s=SVG(h,d['accent'],d['title'],d['subtitle']+'；'+d['note']);s.header(d)
    positions=[(48,150,400),(520,150,400),(992,150,400)]
    for (x,y,w),p in zip(positions,d['panels']):
        s.image(p['pic'],x,y,w,181)
        s.text(x,369,p['title'],29,INK,True)
        s.para(x,401,p['body'],w,22,MUTED,lh=27,maxlines=2)
    # Network topology: endpoints and two possible parallel paths.
    left=(205,557);right=(1235,557);nodes=[(407,557),(620,500),(830,500),(620,610),(830,610),(1033,557)]
    route1=[left,nodes[0],nodes[1],nodes[2],nodes[5],right]
    route2=[left,nodes[0],nodes[3],nodes[4],nodes[5],right]
    for route,color in [(route1,'#267f92'),(route2,'#a76b35')]:
        for u,v in zip(route,route[1:]):s.arrow(*u,*v,color,3.5)
    for x,y in nodes:
        s.circle(x,y,22,'white','#325769',2.5);s.text(x,y+7,'R',19,INK,True,'middle')
    for x,y,lab in [(left[0],left[1],'分组'),(right[0],right[1],'重组')]:
        s.rect(x-72,y-40,144,80,'white','#3c7780',2,14);s.text(x,y+10,lab,27,INK,True,'middle')
    s.text(723,471,'示例路径一',21,'#267f92',True,'middle');s.text(723,655,'示例路径二',21,'#a76b35',True,'middle')
    s.footer(d);return s.done(),h,{'routes':[route1,route2]}
def render_laser(d):
    h=800;s=SVG(h,d['accent'],d['title'],d['subtitle']+'；'+d['note']);s.header(d)
    s.image(d['panels'][0]['pic'],48,163,390,405)
    s.text(48,603,'激光光源',32,INK,True);s.para(48,639,d['panels'][0]['body'],390,23,MUTED,maxlines=2)
    targets=[];routes=[]
    for i,p in enumerate(d['panels'][1:]):
        y=156+i*267; src=(438,365);dst=(565,y+103)
        color=['#27788a','#ad5633'][i]
        poly=[src,(490,365),(490,y+103),dst]
        for u,v in zip(poly,poly[1:]):s.arrow(*u,*v,color,3)
        s.image(p['pic'],565,y,330,211)
        s.para(930,y+32,p['title'],455,28,INK,True,lh=33,maxlines=2)
        s.para(930,y+108,p['body'],455,24,MUTED,lh=30,maxlines=3)
        label=['调制信号 → 引导 → 探测','聚焦 → 吸收 → 材料变化'][i]
        s.text(930,y+190,label,21,color,True)
        routes.append(poly);targets.append((565,y,330,211))
    s.footer(d);return s.done(),h,{'routes':routes}

def raster(svg,d,tmp):
    src=tmp/(d['id']+'.svg');png=tmp/(d['id']+'.png');src.write_text(normalize_svg(svg))
    subprocess.run(['inkscape',str(src),'--export-area-page','--export-type=png','--export-filename='+str(png)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    output=ROOT/d['poster'];output.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(['magick',str(png),'-background',BG,'-alpha','remove','-alpha','off','-strip','-sampling-factor','4:2:0','-quality','86',str(output)],check=True)
    return png
def point_on(poly,t):
    t=max(0,min(1,t));lens=[math.dist(a,b) for a,b in zip(poly,poly[1:])];length=sum(lens);dist=t*length
    for a,b,L in zip(poly,poly[1:],lens):
        if dist<=L:
            f=dist/L if L else 0;return a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f
        dist-=L
    return poly[-1]
def animation(d,png,h,target,tmp):
    # 28+ frames; static visual stays visible, only active regions and data move.
    base=tmp/'gif-base.png'; width=960; scale=width/W
    subprocess.run(['magick',str(png),'-resize',str(width)+'x','-strip',str(base)],check=True)
    palette_file=tmp/'palette.png'
    subprocess.run(['magick',str(base),'+dither','-colors','176','-unique-colors',str(palette_file)],check=True)
    frames=[];N=28;shape_targets=target if isinstance(target,list) else []
    for k in range(N):
        overlay=[]
        def circ(x,y,r,color):
            x*=scale;y*=scale;r*=scale
            overlay.append(f"stroke white stroke-width 1.8 fill '{color}' circle {x:.2f},{y:.2f} {x+r:.2f},{y:.2f}")
        if isinstance(target,dict):
            routes=target['routes']
            for i,poly in enumerate(routes):
                # Offset each pulse. Three distinct packet/signal pulses demonstrate separate paths.
                for j in range(2 if d['type']=='packet' else 1):
                    t=(k/(N-1)*1.20 - .17*i - .14*j)
                    if 0<=t<=1:
                        x,y=point_on(poly,t);circ(x,y,11 if d['type']=='packet' else 9,['#0066cc','#a86100'][i])
        else:
            n=len(shape_targets);i=min(n-1,int(k*n/N));x,y,w,hh=shape_targets[i]
            # Saturated highlight and moving orange marker on active stage; avoid flashes.
            a=(x-4)*scale;b=(y-4)*scale;c=(x+w+4)*scale;e=(y+hh+4)*scale
            overlay.append(f"fill none stroke '{palette(d['accent'])}' stroke-width 5 roundrectangle {a:.2f},{b:.2f} {c:.2f},{e:.2f} 7,7")
            circ(x+min(w-12,12+(w-24)*(k*n/N-i)),y+hh-10,8,'#0066cc')
        fp=tmp/f'f{k:03d}.gif'
        cmd=['magick',str(base)]
        if overlay:cmd+=['-draw',' '.join(overlay)]
        # Quantize via PNG frames first to keep a shared final palette.
        # A shared palette keeps unchanged photo pixels identical between frames.
        subprocess.run(cmd+['+dither','-remap',str(palette_file),'-strip',str(fp)],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);frames.append(fp)
    args=['magick','-delay','18']+[str(x) for x in frames[:-1]]+['-delay','90',str(frames[-1]),'-loop','0','-layers','Optimize',str(ROOT/d['animation'])]
    subprocess.run(args,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
def generate(d):
    with tempfile.TemporaryDirectory(prefix='empires-v38-') as work:
        tmp=Path(work)
        if d['type']=='overview':svg,h,t=render_overview(d)
        elif d['type']=='lanes':svg,h,t=render_lanes(d)
        elif d['type']=='packet':svg,h,t=render_packet(d)
        elif d['type']=='laser':svg,h,t=render_laser(d)
        else:svg,h,t=render_story(d)
        png=raster(svg,d,tmp)
        if d['animation']:animation(d,png,h,t,tmp)
    print(d['id'],(ROOT/d['poster']).stat().st_size, (ROOT/d['animation']).stat().st_size if d['animation'] else '',flush=True)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--only',nargs='*',help='Regenerate only the named IDs')
    parser.add_argument('--jobs',type=int,default=2)
    args=parser.parse_args();data=json.loads(MANIFEST.read_text())
    diagrams=[d for d in data['diagrams'] if not args.only or d['id'] in args.only]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results=list(pool.map(generate,diagrams))
if __name__=='__main__':main()
