#!/usr/bin/env python3
"""Build the public visual edition from the book's canonical Markdown and CSV.

No external runtime requests or copies of external product imagery. Pandoc is
only a build dependency; the deployed website is static and works under a
GitHub project subpath as well as at the root of a local web server.
"""
from __future__ import annotations
import argparse, csv, hashlib, html, json, os, re, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit, unquote
from generate_publication import build as build_publication
import story_edition
from apple_diagrams import eligible as styled_diagram, normalize_svg, VERSION as VISUAL_SYSTEM

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/zgpeace/business-empires/blob/main/"
DIRS = ("cases", "products", "culture", "compensation", "companies", "atlas",
        "visuals", "product-visuals", "comparisons", "frameworks", "images", "logos", "reviews", "photos", "history", "site")
ASSETS = {".svg", ".png", ".jpg", ".jpeg", ".webp", ".gif", ".csv", ".txt", ".pdf"}
CATEGORIES = {"1":"零售与货架", "2":"数字入口与模型", "3":"内容与游戏", "4":"日常消费",
              "5":"设计与品牌", "6":"资金与信任", "7":"出行与交付", "8":"工程与制造"}

def read(p): return (ROOT / p).read_text(encoding="utf-8-sig")
def cells(line): return [v.strip() for v in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
def rows(p): return [cells(l) for l in read(p).splitlines() if l.startswith("| ")]
def first_link(s):
    m = re.search(r"\[([^\]]+)\]\(([^)]+)\)", s)
    return (m.group(1), html.unescape(m.group(2))) if m else ("", "")
def clean(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return html.unescape(re.sub(r"<[^>]*>", "", s).replace("**", "").replace("\\|","|")).strip()
def slug_for(s):
    m = re.search(r"(?:cases|products|culture|compensation)/([\d]{2,}-[\w-]+)\.md", s)
    return m.group(1) if m else ""
def img_src(s):
    m = re.search(r'<img\s+[^>]*src="([^"]+)"', s, re.I)
    return html.unescape(m.group(1)) if m else ""
def asset(s):
    return s[3:] if s.startswith("../") else s
def dataset(p):
    with (ROOT/p).open(encoding="utf-8-sig", newline="") as f: return list(csv.DictReader(f))

def build_data():
    companies = {}
    for line in read("atlas/routes.txt").splitlines():
        if not line.strip(): continue
        slug, cat, opportunity, position, *stages = line.split("|")
        companies[slug] = dict(slug=slug, category=CATEGORIES[cat], categoryId=cat,
                               opportunity=opportunity, position=position, stages=stages,
                               diagram=f"visuals/{slug}.svg", timeline=f"atlas/{slug}.svg")
    for r in rows("companies/README.md"):
        if len(r)<5 or not (slug:=slug_for(r[1])): continue
        label = first_link(r[1])[0]
        parts = r[1].split("<br>")
        place = clean(parts[-1]).split("｜",1)[0]
        companies[slug].update(name=label, origin=place, founded=clean(r[2]),
                               sector=clean(parts[-1]), logo=asset(img_src(r[0])),
                               photo=asset(img_src(r[3])), photoSource=first_link(r[3])[1],
                               photoLabel=first_link(r[3])[0], highlight=clean(r[4]))
    for c in companies.values():
        m = re.search(r"\b(16\d{2}|17\d{2}|18\d{2}|19\d{2}|20\d{2})\b", c.get("founded", ""))
        y = int(m.group()) if m else 0
        c["foundedYear"] = y
        c["era"] = next((label for lo,hi,label in ((1600,1749,"1750年前 历史源流"),(1750,1849,"1750–1849 蒸汽与机械化"),(1850,1913,"1850–1913 钢铁与电气"),(1914,1945,"1914–1945 规模制造"),(1946,1979,"1946–1979 战后工业与电子"),(1980,1999,"1980–1999 全球化与数字化"),(2000,9999,"2000–至今 平台与AI")) if lo <= y <= hi),"年代未核实")
    for r in rows("frameworks/case-map.md"):
        if len(r)<4 or not (slug:=slug_for(r[0])): continue
        companies[slug].update(models=[dict(label=first_link(x)[0], path="frameworks/"+first_link(x)[1].replace(".md",".html")) for x in r[1:3]], question=clean(r[3]))
    for r in rows("products/README.md"):
        if len(r)<5 or not (slug:=slug_for(r[0])): continue
        companies[slug].update(productStory=clean(r[2]), latest=clean(r[3]), latestSource=first_link(r[4])[1])
    products=[]
    for slug,c in sorted(companies.items(),key=lambda x:int(x[0].split('-',1)[0])):
        text=read(f"products/{slug}.md")
        sections=re.split(r'<a name="(p\d+)"></a>', text)
        for anchor,section in zip(sections[1::2], sections[2::2]):
            h=re.search(r"^##\s+\d+\s*·\s*(.+)$",section,re.M)
            if not h: raise ValueError(f"Missing product heading: {slug}#{anchor}")
            name=clean(h.group(1))
            background=re.search(r"\*\*背景与选择：\*\*\s*([^\n]+)",section)
            key=re.search(r"\*\*关键数据：\*\*\s*([^\n]+)",section)
            diagram=re.search(r"!\[[^\]]+\]\(\.\./((?:product-visuals|visuals|history/civilization/deep/story-illustrations)/[^)]+\.svg)\)",section)
            products.append(dict(slug=slug, anchor=anchor, name=name, company=c["name"],
                category=c["category"], background=clean(background.group(1)) if background else "",
                evidence=clean(key.group(1)) if key else "", diagram=diagram.group(1) if diagram else "",
                photo=asset(img_src(section)), article=f"products/{slug}.html#{anchor}"))
        c["productCount"]=sum(p["slug"]==slug for p in products)
        case=read(f"cases/{slug}.md")
        c["title"]=case.splitlines()[0].lstrip("# ").strip()
        if not all(c.get(k) for k in ("name","models","latest","productCount")):
            raise ValueError(f"Missing company index fields: {slug}")
    topics=[]
    for group in ("comparisons","frameworks"):
        for p in sorted((ROOT/group).glob("0[1-9]-*.md")):
            s=p.read_text(encoding="utf-8")
            figs=[dict(label=clean(a),src=f"{group}/{b}") for a,b in re.findall(r"!\[([^\]]+)\]\((figures/[^)]+\.svg)\)",s)]
            topics.append(dict(group=group, title=s.splitlines()[0].lstrip("# "), path=f"{group}/{p.stem}.html", figures=figs))
    galleries=[]
    for c in sorted(companies.values(),key=lambda x:int(x["slug"].split("-",1)[0])):
        galleries.append(dict(title=c["title"],src=c["diagram"],path=f"cases/{c['slug']}.html#图解开场",kind="企业机制",slug=c["slug"]))
    for p in products:
        if p["diagram"] and not p["diagram"].startswith("history/civilization/deep/story-illustrations/"):
            galleries.append(dict(title=p["company"]+" · "+p["name"],src=p["diagram"],path=p["article"],kind="产品决策",slug=p["slug"]))
    for t in topics:
        for f in t["figures"]:
            galleries.append(dict(title=f["label"],src=f["src"],path=t["path"],kind="产业比较" if t["group"]=="comparisons" else "商业模型",slug=""))
    # Include other numerical/AWS diagrams from the two canonical indices without duplicates.
    seen={g["src"] for g in galleries}
    for folder in ("visuals","product-visuals"):
        for label,name in re.findall(r"\[([^\]]+)\]\(([^)/]+\.svg)\)",read(f"{folder}/README.md")):
            path=f"{folder}/{name}"
            if path not in seen:
                galleries.append(dict(title=clean(label),src=path,path=f"{folder}/README.html",kind="其他图解",slug=""))
                seen.add(path)
    galleries.append(dict(title="工业革命以来的企业帝国历史地图",src="images/industrial-timeline.svg",path="history/README.html",kind="历史地图",slug=""))
    civilization=json.loads(read("history/civilization50.json"))
    civilization["journey"]=json.loads(read("history/civilization/deep/journey.json"))
    civilization["strategy"]=json.loads(read("history/civilization/deep/strategy-atlas.json"))
    civilization["classics"]=json.loads(read("history/civilization/deep/classic-stories.json"))
    civilization["bookEdition"]=json.loads(read("history/civilization/book/book.json"))
    edition=civilization["bookEdition"]
    story_edition.manifest(edition)
    roles=json.loads(read("history/civilization/book/narratives/roles.json"))
    assert len(roles)==63 and set(roles)=={s for g in civilization['selection']['groups'] for s in g['slugs']}
    civilization['selection']['roles']=roles
    galleries.append(dict(title="经典阅读版：五篇20个故事",src=edition["diagram"],path="BOOK.html",kind="经典阅读版",slug=""))
    for part in edition["parts"]:
        spread=part["spread"]
        galleries.append(dict(title=spread["title"],src=spread["diagram"],path=spread["path"].replace(".md",".html"),kind="经典阅读版",slug=""))
        for chapter in part["chapters"]:
            galleries.append(dict(title=chapter["title"],src=chapter["diagram"],path=chapter["path"].replace(".md",".html"),kind="经典阅读版",slug=chapter["slug"]))

    civilization["origins"]=json.loads(read("history/civilization/origins.json"))
    origins=civilization["origins"]
    galleries.append(dict(title="四千年商业文明：三条演进路线",src=origins["map"],path="BUSINESS-CIVILIZATION.html",kind="商业文明序章",slug=""))
    galleries.append(dict(title="商业文明的成长、断裂与重建",src=origins["resilienceMap"],path="BUSINESS-CIVILIZATION.html",kind="商业文明序章",slug=""))
    galleries.append(dict(title="战争与战间期贸易证据",src=origins["tradeChart"],path="BUSINESS-CIVILIZATION.html#origin-ww1",kind="商业文明序章",slug=""))
    for field, title, anchor in (("moneyMap","货币五千年","#money-evolution"),("moneyMechanism","货币与支付的机制","#money-evolution"),("moneyInclusion","全球成年人账户拥有率","#origin-money-digital")):
        galleries.append(dict(title=title,src=origins[field],path="BUSINESS-CIVILIZATION.html"+anchor,kind="商业文明序章",slug=""))
    for r in origins["stages"]:
        path=r["path"].replace(".md",".html")
        if "/deep/scene-images/" not in r["image"]:
            galleries.append(dict(title=r["title"],src=r["image"],path=path,kind=r["kind"],slug=""))
        for a in r["archives"]:
            galleries.append(dict(title=r["title"]+" · 档案对照",src=a["image"],path=path,kind="历史档案",slug=""))
    classic_by_slug={r["slug"]:r for r in civilization["classics"]["stories"]}
    for g in civilization["groups"]:
        for c in g["companies"]:
            c["classic"]=classic_by_slug[c["slug"]]
    for item in civilization["classics"]["stories"]+civilization["classics"]["responsibility"]:
        galleries.append(dict(title=item["name"]+" · "+item["title"],src=item["sceneImage"],path=item["path"].replace(".md",".html"),kind=item["sceneKind"],slug=item["slug"] if item["slug"] in classic_by_slug else ""))
        if item.get("archiveImage"):
            galleries.append(dict(title=item["title"]+" · 档案对照",src=item["archiveImage"]["image"],path=item["path"].replace(".md",".html"),kind="历史档案",slug=item["slug"]))
        if item.get("contextImage"):
            galleries.append(dict(title=item["title"]+" · 补充场景",src=item["contextImage"],path=item["path"].replace(".md",".html"),kind="原创历史场景复原",slug=item["slug"]))
        galleries.append(dict(title=item["name"]+" · "+item["title"],src=item["figure"],path=item["path"].replace(".md",".html"),kind="经典企业故事图解" if item["slug"] in classic_by_slug else "商业责任与安全",slug=item["slug"] if item["slug"] in classic_by_slug else ""))
        if item.get("illustration"):
            galleries.append(dict(title=item["title"]+" · 原创编辑插画",src=item["illustration"],path=item["path"].replace(".md",".html"),kind="商业责任与安全",slug=""))

    for item in civilization["selection"]["newStories"]:
        galleries.append(dict(title=item["name"]+" · "+item["title"],src=item["sceneImage"],path=item["path"].replace(".md",".html"),kind=item["sceneKind"],slug=item["slug"]))
    # The OpenAI scene is reused from the classic gallery, only add Google's new science illustration.
    for item in civilization["selection"]["spotlights"]:
        if item["slug"]=="02-google":
            galleries.append(dict(title=item["name"]+" · "+item["title"],src=item["sceneImage"],path=item["path"].replace(".md",".html"),kind=item["sceneKind"],slug=item["slug"]))
    for g in civilization["groups"]:
        galleries.append(dict(title=g["title"],src=g["figure"],path="README.html",kind="商业文明精选",slug=""))
        for c in g["companies"]:
            if c["extra"]:
                galleries.append(dict(title=c["name"]+" · 文明精选",src=c["diagram"],path=c["path"].replace(".md",".html"),kind="商业文明精选",slug=""))
    for p in civilization["newProducts"]:
        galleries.append(dict(title=p["company"]+" · "+p["name"],src=p["diagram"],path=p["article"],kind="新增精选产品",slug=p["slug"]))
    galleries.append(dict(title="商业文明技术接力",src=civilization["overview"],path="README.html",kind="商业文明精选",slug=""))
    founder= civilization["founderOverview"]
    galleries.append(dict(title="创始人：创业能力路径",src=founder["diagram"],path=founder["path"].replace(".md",".html"),kind="创始人与关键人物",slug=""))
    current=civilization["currentOverview"]
    galleries.append(dict(title="雅虎早期全球受众与浏览量（2000–2001）",src="history/civilization/yahoo-evidence.svg",path=current["path"].replace(".md",".html")+"#current-yahoo",kind="企业经营数据",slug="yahoo"))
    portfolio=civilization["portfolio"]
    ranking=civilization["ranking"]
    galleries.append(dict(title="62个达到评分线对象的六维影响评分",src=ranking["diagram"],path=ranking["path"].replace(".md",".html"),kind="文明影响力评分",slug=""))
    for key,title in (("poster","现代商业文明城市全景"),("diagram","十类能力与精选对象数量"),("metricsDiagram","十类产业最新经营证据")):
        galleries.append(dict(title=title,src=portfolio[key],path=current["path"].replace(".md",".html"),kind="企业经营数据",slug=""))
    for lesson in civilization["lessons"]:
        galleries.append(dict(title=lesson["name"]+"第一课："+lesson["question"],src=lesson["diagram"],path=lesson["path"].replace(".md",".html"),kind="核心技术第一课",slug=""))
    for topic in civilization["deepTopics"]:
        for src in topic["figures"]:
            galleries.append(dict(title=topic["title"]+" · "+Path(src).stem,src=src,path=topic["path"].replace(".md",".html"),kind="商业文明深度专题",slug=""))
    for g in civilization["atlas"]["figures"]:
        galleries.append(dict(title=g["title"],src=g["src"],path=g["path"].replace(".md",".html"),kind="现代商业文明图谱",slug=""))
    for g in civilization["journey"]["figures"]:
        galleries.append(dict(title=g["title"],src=g["src"],path=g["path"].replace(".md",".html"),kind="现代商业文明历史旅程",slug=""))
    for g in civilization["strategy"]["figures"]:
        galleries.append(dict(title=g["title"],src=g["src"],path=g["path"].replace(".md",".html"),kind="商业决策长案例",slug=""))
    for r in civilization["strategy"]["cases"]:
        for g in [r,*r["relatedStories"]]:
            galleries.append(dict(title=g["figureTitle"],src=g["figure"],path=g["path"].replace(".md",".html"),kind="独立历史故事图解",slug=r["slug"]))
            if g.get("illustration"):
                galleries.append(dict(title=g["figureTitle"]+" · 原创编辑插画",src=g["illustration"],path=g["path"].replace(".md",".html"),kind="历史故事插画",slug=r["slug"]))
    for name,title in (("value-cooperation.svg","交易与社会价值"),("japan-wellbeing.svg","日本增长与预期寿命")):
        galleries.append(dict(title=title,src="history/civilization/deep/story-illustrations/"+name,path="PREFACE.html",kind="写作初心与证据",slug=""))
    datasets={key:dataset(p) for key,p in (
        ("industry","comparisons/data.csv"),("models","frameworks/data.csv"),
        ("pay","compensation/data.csv"),("career","compensation/career-metrics.csv"))}
    visual_edition=json.loads(read("history/civilization/visual-upgrades.json"))
    visual_edition_v39=json.loads(read("history/civilization/visual-upgrades-v39.json"))
    visual_rows=visual_edition["diagrams"]+visual_edition_v39["diagrams"]
    visual_upgrades={old:{**{k:r[k] for k in ("id","poster","animation","title","subtitle","note")},"credit":"credits.html#"+("v39" if r in visual_edition_v39["diagrams"] else "v38")} for r in visual_rows for old in r["legacy"]}
    return dict(visualUpgrades=visual_upgrades,visualEdition=dict(cover=visual_edition["cover"],index="VISUAL-ATLAS.html",count=len(visual_rows),animations=sum(bool(r["animation"]) for r in visual_rows)),civilization=civilization,companies=sorted(companies.values(),key=lambda x:int(x["slug"].split("-",1)[0])),products=products,
                topics=topics, galleries=galleries, datasets=datasets,
                categories=list(CATEGORIES.values()), stats=dict(companies=len(companies),
                    products=len(products),figures=len(galleries),topics=len(topics),
                    pay=len(datasets["pay"]),industry=len(datasets["industry"]),
                    models=len(datasets["models"]),career=len(datasets["career"])))

def nav(base):
    return f'<header class="topbar"><div class="navwrap"><a class="brand" href="{base}index.html"><span class="brandmark">图</span> 图解商业帝国</a><nav aria-label="主导航"><a href="{base}index.html#origins">商业文明序章</a><a href="{base}index.html#book-edition">经典20篇</a><a href="{base}index.html#featured">精选63</a><a href="{base}index.html#companies">企业档案</a><a href="{base}index.html#products">产品</a><a href="{base}index.html#gallery">图解</a><a href="{base}index.html#timeline">时间轴</a><a href="{base}index.html#topics">专题</a><a href="{base}index.html#journey">历史旅程</a><a href="{base}index.html#decisions">决策故事</a><a href="{base}index.html#data">数据</a><a href="{base}index.html#practice">练习</a></nav><div class="header-tools"><a class="home-link" href="https://zgpeace.github.io/" aria-label="返回 zgpeace 首页">总站</a><a class="github" href="https://github.com/zgpeace/business-empires">GitHub ↗</a><button class="theme-toggle" id="theme" type="button" aria-label="切换深色模式">☾</button></div></div></header>'

def rewrite_link(href,rel,mdset,assetset):
    split=urlsplit(html.unescape(href))
    if split.scheme or href.startswith(("//","#")) or not split.path: return href
    resolved=os.path.normpath(str(Path(rel).parent / unquote(split.path))).replace(os.sep,"/")
    if resolved in mdset:
        target = split.path[:-3]+".html"
        if resolved == "README.md" and split.fragment and rel != "README.md":
            target = target.removesuffix("README.html")+"README-RESEARCH-ARCHIVE.html"
        return html.escape(target+("?" + split.query if split.query else "")+("#"+split.fragment if split.fragment else ""),quote=True)
    if resolved in assetset or resolved=="index.html": return href
    if resolved.startswith("../"): return href
    # Original public repo remains the source for unsupported/noncopied file types.
    return html.escape(REPO+resolved+("#"+split.fragment if split.fragment else ""),quote=True)

def render_mermaid(text,rel,out):
    """Render the book's simple Mermaid flowcharts locally; preserve source for other syntax."""
    node = r'([A-Za-z][A-Za-z0-9_]*)(?:\[([^\]]*)\]|\{([^}]*)\})?'
    pattern = re.compile(r'^\s*'+node+r'\s*(-->|---|-\.->|-\.(.*?)\.->)\s*(?:\|([^|]+)\|\s*)?'+node+r'\s*$')
    q = lambda x: json.dumps(x.strip('"'),ensure_ascii=False)
    def render(m):
        code=m.group(1)
        lines=code.strip().splitlines()
        if not lines or not re.fullmatch(r'flowchart (LR|TD|TB)',lines[0].strip()):
            return m.group(0)
        direction="LR" if lines[0].strip().endswith("LR") else "TB"
        nodes={}; edges=[]
        for line in lines[1:]:
            if not line.strip():continue
            x=pattern.fullmatch(line)
            if not x:return m.group(0)
            a,al,ad,kind,dashed,label,b,bl,bd=x.groups()
            for ident,label1,decision in ((a,al,ad),(b,bl,bd)):
                if label1 is not None or decision is not None:
                    nodes[ident]=(label1 if label1 is not None else decision,decision is not None)
                elif ident not in nodes:nodes[ident]=(ident,False)
            attrs=[]
            if kind!="-->":
                if kind=="---":attrs.append("arrowhead=none")
                else:attrs.append("style=dashed")
            if label or dashed:attrs.append("label="+q(label or dashed))
            edges.append(q(a)+" -> "+q(b)+" ["+",".join(attrs)+"];")
        dot=['digraph G {','graph [rankdir='+direction+', bgcolor="#f5f5f7", pad="0.22", nodesep="0.4", ranksep="0.55"];',
            'node [shape=box, style="rounded,filled", fillcolor="#ffffff", color="#d2d2d7", fontcolor="#1d1d1f", fontname="Noto Sans CJK SC", fontsize=12, margin="0.18,0.12"];',
            'edge [color="#0066cc", fontcolor="#515154", fontname="Noto Sans CJK SC", fontsize=10, arrowsize=0.8];']
        for ident,(label,decision) in nodes.items():
            dot.append(q(ident)+' [label='+q(label)+(', shape=diamond, fillcolor="#eaf3ff", color="#0066cc"' if decision else '')+'];')
        dot.extend(edges);dot.append('}')
        # Hash the source, so generated graphs are deterministic and concurrent builds safe.
        path="assets/diagrams/"+hashlib.sha256(code.encode()).hexdigest()[:20]+".svg"
        dest=out/path
        dest.parent.mkdir(parents=True,exist_ok=True)
        svg=subprocess.run(["dot","-Tsvg"],input="\n".join(dot),text=True,capture_output=True,check=True).stdout
        dest.write_text(normalize_svg(svg,path),encoding="utf-8")
        base="../"*len(Path(rel).parent.parts)
        return '\n<figure class="rendered-flowchart"><img src="'+base+path+'" alt="原文流程图；详细关系请查看下方源码"><figcaption>原文流程图 · 点击图片放大</figcaption><details><summary>查看原始 Mermaid 源码</summary><pre>'+html.escape(code)+'</pre></details></figure>\n'
    return re.sub(r'^```mermaid\s*\n(.*?)\n```\s*$',render,text,flags=re.M|re.S)

def article(p,out,mdset,assetset):
    rel=p.relative_to(ROOT).as_posix()
    if rel=="BOOK.md":
        story_edition.build(out)
        return rel
    text=p.read_text(encoding="utf-8-sig")
    title=text.splitlines()[0].lstrip("# ").strip() if text.strip() else p.stem
    for tag in re.findall(r"<\s*([a-zA-Z][\w-]*)\b",text):
        if tag.lower() in {"script","iframe","object","embed"}: raise ValueError(f"Unsafe raw tag in {rel}")
    # Readers with old bookmarks can enter the matching narrative directly.
    chapter=re.fullmatch(r"history/civilization/book/(\d{2})-[^/]+\.md",rel)
    if chapter:
        jump=f'[读这一章的人物故事 →](https://zgpeace.github.io/business-empires/BOOK.html#chapter-{int(chapter[1])})'
        text=jump+'\n\n'+text
    text=render_mermaid(text,rel,out)
    body=subprocess.run(["pandoc","--from=gfm+raw_html","--to=html5","--wrap=none"],input=text,text=True,capture_output=True,check=True).stdout
    body=re.sub(r'href="([^"]+)"',lambda m:'href="'+rewrite_link(m.group(1),rel,mdset,assetset)+'"',body)
    body=re.sub(r"<img\b(?![^>]*\bloading=)",'<img loading="lazy" decoding="async"',body)
    base="../"*len(Path(rel).parent.parts)
    toc=[]
    for m in re.finditer(r'<h2\s+id="([^"]+)"[^>]*>(.*?)</h2>',body,re.S):
        toc.append(f'<a href="#{m.group(1)}">{html.escape(html.unescape(re.sub("<[^>]*>","",m.group(2))))}</a>')
    toc_html='<nav class="article-toc" aria-label="章节导航"><strong>本篇目录</strong>'+''.join(toc)+'</nav>' if toc else ""
    slug=p.stem
    quick=""
    if re.fullmatch(r"\d{2,}-[\w-]+",slug) and p.parent.name in {"cases","products","culture","compensation"}:
        quick='<div class="quicklinks">'+''.join(f'<a{" aria-current=\"page\"" if p.parent.name==folder else ""} href="{base}{folder}/{slug}.html">{label}</a>' for folder,label in (("cases","企业故事"),("products","产品成长史"),("culture","员工文化"),("compensation","薪酬与晋升")))+f'<a href="{base}index.html#timeline/{slug}">时间轴</a></div>'
    page=f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} · 图解商业帝国</title><link rel="stylesheet" href="{base}assets/styles.css?v=apple-editorial-v47-20270101"><script src="{base}assets/theme.js?v=apple-editorial-v47-20270101"></script><script defer src="{base}assets/article.js?v=apple-editorial-v47-20270101"></script></head><body>{nav(base)}<main class="article-shell"><div class="article-toolbar"><a href="{base}index.html#companies">← 返回企业图鉴</a><button id="mark-read" data-path="{html.escape(rel)}">标为已读</button><a href="{REPO}{rel}">原始 Markdown ↗</a></div>{quick}<div class="article-layout"><article class="prose">{body}</article>{toc_html}</div></main><footer class="footer">图解商业帝国 · 案例与公开证据 · <a href="{base}index.html">探索全书</a></footer><dialog id="image-dialog"><button aria-label="关闭放大图">关闭</button><img alt=""></dialog></body></html>'''
    dest=out/Path(rel).with_suffix(".html")
    dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(page,encoding="utf-8")
    return rel

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--output",default="_site");parser.add_argument("--partial",action="store_true",help="Local preview with a partial repository; production must be strict.");args=parser.parse_args()
    out=(ROOT/args.output).resolve()
    if out==ROOT or ROOT not in out.parents or out.name.startswith("."): raise ValueError("Output must be a non-hidden child of repository")
    if out.exists(): shutil.rmtree(out)
    out.mkdir()
    data=build_data()
    (out/"assets").mkdir()
    for f in ("styles.css","theme.js","app.js","article.js"): shutil.copyfile(ROOT/"site"/f,out/"assets"/f)
    shutil.copyfile(ROOT/"site/index.html",out/"index.html")
    (out/"assets/book.json").write_text(json.dumps(data,ensure_ascii=False,separators=(",",":")),encoding="utf-8")
    (out/".nojekyll").touch()
    files=list(ROOT.glob("*.md"))
    assets=[]
    for folder in DIRS:
        directory=ROOT/folder
        if not directory.exists(): continue
        files.extend(p for p in directory.rglob("*.md") if p.is_file())
        assets.extend(p for p in directory.rglob("*") if p.is_file() and p.suffix.lower() in ASSETS)
    assets.append(ROOT/"history/civilization/portfolio-audit.json")
    assets.append(ROOT/"history/civilization/book/narratives/ecosystems.json")
    assets.append(ROOT/"history/civilization/impact-ranking.json")
    mdset={p.relative_to(ROOT).as_posix() for p in files}
    assetset={p.relative_to(ROOT).as_posix() for p in assets}
    styled=0
    for p in assets:
        rel=p.relative_to(ROOT);dest=out/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        if styled_diagram(rel):
            dest.write_text(normalize_svg(p.read_text(encoding="utf-8"),rel),encoding="utf-8")
            styled+=1
        else:shutil.copyfile(p,dest)
    print(f"{VISUAL_SYSTEM}: {styled} vector diagrams; photo and logo files copied unchanged")
    with ThreadPoolExecutor(max_workers=4) as pool: list(pool.map(lambda p:article(p,out,mdset,assetset),files))
    print(f"Publication proof: {build_publication(out)} designed pages")
    if not args.partial:
        assert len(data["companies"])>=55 and len(data["products"])>=335
        for c in data["companies"]:
            for folder in ("cases","products","culture","compensation"):
                assert (out/f"{folder}/{c['slug']}.html").is_file(), (c["slug"],folder)
            for key in ("diagram","timeline"): assert (out/c[key]).is_file(),c[key]
        for g in data["galleries"]: assert (out/g["src"]).is_file(),g
    print(f"Built {len(files)} HTML articles, {len(assets)} local assets; index: {data['stats']}")

if __name__=="__main__": main()

