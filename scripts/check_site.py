#!/usr/bin/env python3
"""Check that the public website preserves the book's reading paths and data."""
import argparse, csv, json, re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--partial", action="store_true", help="Only for an incomplete local preview.")
args = parser.parse_args()
OUT = ROOT / "_site"
data = json.loads((OUT / "assets/book.json").read_text(encoding="utf-8"))

class IDs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.ids.update(a[k] for k in ("id", "name") if a.get(k))

cache = {}
def check_path(url):
    u = urlsplit(url)
    if u.scheme or u.netloc:
        assert u.scheme in ("https", "http"), url
        return
    path = OUT / unquote(u.path)
    assert path.is_file(), url
    if u.fragment and path.suffix == ".html":
        if path not in cache:
            reader = IDs()
            reader.feed(path.read_text(encoding="utf-8"))
            cache[path] = reader.ids
        assert unquote(u.fragment) in cache[path], url

for name in ["index.html", ".nojekyll", "assets/app.js", "assets/article.js", "assets/styles.css", "assets/theme.js"]:
    check_path(name)

assert len(data["companies"]) >= 235 and len(data["products"]) >= 1115
assert [int(c["slug"].split("-",1)[0]) for c in data["companies"]] == list(range(1,len(data["companies"])+1))
check_path("history/README.html")
check_path("ARCHIVE.html")
check_path("README.html")
selection=[c for g in data["civilization"]["groups"] for c in g["companies"]]
assert len(selection)==len({c["slug"] for c in selection})==50
for c in selection:
    check_path(c["path"].replace(".md",".html"))
    check_path(c["diagram"])
    if c["products"]: check_path(c["products"].replace(".md",".html"))
for g in data["civilization"]["groups"]: check_path(g["figure"])
for c in selection:
    for key in ("culture","pay"):
        if c.get(key) and (not args.partial or c["slug"] in data["civilization"]["newCompanies"]):
            check_path(c[key].replace(".md",".html"))
for t in data["civilization"]["deepTopics"]:
    check_path(t["path"].replace(".md",".html"))
    check_path(t["preview"])
    for src in t["figures"]: check_path(src)
for c in selection: check_path(c["decision"].replace(".md",".html"))
for p in data["civilization"]["newProducts"]:
    check_path(p["article"])
    check_path(p["diagram"])
for c in selection:
    assert c["current"]["source"].startswith("https://")
    check_path(c["current"]["path"].replace(".md",".html"))
portfolio=data["civilization"]["portfolio"]
assert len(portfolio["extensions"])==41 and portfolio["selectedCount"]==91
assert len({r["slug"] for r in selection+portfolio["extensions"]})==91
for key in ("diagram","metricsDiagram","poster","auditData"): check_path(portfolio[key])
check_path(portfolio["audit"].replace(".md",".html"))
for r in portfolio["extensions"]:
    for key in ("path","productPath","culture","pay","currentPath"):
        check_path(r[key].replace(".md",".html"))
    check_path(r["diagram"])
check_path(data["civilization"]["currentOverview"]["diagram"])
check_path(data["civilization"]["currentOverview"]["path"].replace(".md",".html"))
for c in selection: check_path(c["people"]["path"].replace(".md",".html"))
check_path(data["civilization"]["founderOverview"]["diagram"])
check_path(data["civilization"]["founderOverview"]["path"].replace(".md",".html"))
check_path(data["civilization"]["overview"])
assert len(data["civilization"]["lessons"])==5
for lesson in data["civilization"]["lessons"]:
    check_path(lesson["path"].replace(".md",".html"))
    check_path(lesson["diagram"])
check_path("images/industrial-timeline.svg")
assert all(c.get("era") and c.get("foundedYear") for c in data["companies"])
for company in ("56-standard-oil","57-bell-system","58-general-electric","59-ford"):
    assert any(c["slug"] == company for c in data["companies"])
assert len(data["galleries"]) >= 201 and len(data["topics"]) >= 11
assert len({c["slug"] for c in data["companies"]}) == len(data["companies"])
assert len({p["article"] for p in data["products"]}) == len(data["products"])
assert len({g["src"] for g in data["galleries"]}) == len(data["galleries"])
for c in data["companies"]:
    for folder in ["cases", "products", "culture", "compensation"]:
        if not args.partial or folder in ("cases", "products"):
            check_path(f"{folder}/{c['slug']}.html")
    check_path(c["diagram"])
    check_path(c["timeline"])
    if c["logo"] and not args.partial:
        check_path(c["logo"])
    assert len(c["stages"]) >= 3, c["slug"]
    assert c["productCount"] == sum(p["slug"] == c["slug"] for p in data["products"])
    for m in c["models"]:
        check_path(m["path"])
    assert c["latestSource"].startswith("https://"), c["slug"]
for p in data["products"]:
    check_path(p["article"])
    if p["diagram"]:
        check_path(p["diagram"])
for g in data["galleries"]:
    check_path(g["src"])
    check_path(g["path"])
for t in data["topics"]:
    check_path(t["path"])
    for f in t["figures"]:
        check_path(f["src"])
for key,rel in {"industry":"comparisons/data.csv","models":"frameworks/data.csv",
                "pay":"compensation/data.csv","career":"compensation/career-metrics.csv"}.items():
    check_path(rel)
    with (OUT / rel).open(encoding="utf-8-sig", newline="") as f:
        assert data["datasets"][key] == list(csv.DictReader(f)), rel
    assert all(row["url"].startswith(("https://", "http://")) for row in data["datasets"][key]), rel

# All current Mermaid flowcharts must also have visual, local assets.
generated = list((OUT / "assets/diagrams").glob("*.svg"))
assert len(generated) >= 22, "Original flowcharts were not rendered"
for p in OUT.rglob("*.html"):
    for src in re.findall(r'src="([^"]*assets/diagrams/[^"]+\.svg)"',p.read_text(encoding="utf-8")):
        assert (p.parent / src).is_file(), (p, src)

# Site-specific key product destinations should remain independently navigable.
for product in ("AWS S3", "AWS EC2", "AWS Lambda"):
    assert any(p["name"] == product for p in data["products"]), product
print(f"PASS: {len(data['companies'])} companies, {len(data['products'])} product anchors, {len(data['galleries'])} visual links, 4 unchanged CSV datasets.")

atlas=data["civilization"]["atlas"]
assert len(atlas["decisionLab"])==50
for g in atlas["figures"]:
    check_path(g["src"])
    check_path(g["path"].replace(".md",".html"))
for r in atlas["decisionLab"]:
    check_path(r["path"].replace(".md",".html"))
    check_path("history/civilization/deep/decisions.html#lab-"+r["slug"])
for r in atlas["cases"]:
    check_path("history/civilization/deep/decisions.html#case-"+r["slug"])
assert len(atlas["relations"])==20 and len(atlas["quiz"])==5
print("PASS: atlas figure paths, data and 60 new article anchors")

journey=data["civilization"]["journey"]
assert len(journey["cards"])==50 and len(journey["figures"])==8
for g in journey["figures"]:
    check_path(g["src"])
    check_path(g["path"].replace(".md",".html"))
for c in journey["cards"]:
    check_path("history/civilization/deep/journey-cards.html#journey-"+c["slug"])
    check_path(c["path"].replace(".md",".html"))
for c in journey["cases"]:
    check_path("history/civilization/deep/journey-decisions.html#story-"+c["slug"])
print("PASS: history journey assets and 62 unique study anchors")


strategy=data["civilization"]["strategy"]
assert len(strategy["cases"])==50 and len(strategy["figures"])==3
for r in strategy["cases"]:
    check_path("history/civilization/deep/strategy-atlas.html#index-"+r["slug"])
    check_path(r["path"].replace(".md",".html"))
    for more in r["relatedStories"]:check_path(more["path"].replace(".md",".html"))
for g in strategy["figures"]:
    check_path(g["src"])
    assert any(x["src"]==g["src"] for x in data["galleries"])
story_figures=set()
for r in strategy["cases"]:
    for item in [r,*r["relatedStories"]]:
        check_path(item["figure"])
        assert any(x["src"]==item["figure"] and x["path"]==item["path"].replace(".md",".html") for x in data["galleries"])
        story_figures.add(item["figure"])
        if item.get("illustration"):check_path(item["illustration"])
assert len(story_figures)==52
check_path("PREFACE.html")
for name in ("value-cooperation.svg","japan-wellbeing.svg"):
    check_path("history/civilization/deep/story-illustrations/"+name)
print("PASS: all 52 long decisions have individual gallery figures; preface and editorial illustrations ready")

classic=data["civilization"]["classics"]
assert len(classic["stories"])==50 and len(classic["responsibility"])==2
assert {c["slug"] for g in data["civilization"]["groups"] for c in g["companies"]}=={r["slug"] for r in classic["stories"]}
for g in data["civilization"]["groups"]:
    for c in g["companies"]:assert c["classic"]["slug"]==c["slug"]
for r in classic["stories"]+classic["responsibility"]:
    check_path(r["path"].replace(".md",".html"));check_path(r["figure"])
    assert any(g["src"]==r["figure"] and g["path"]==r["path"].replace(".md",".html") for g in data["galleries"])
    if r.get("illustration"):check_path(r["illustration"])
print("PASS: all 50 classic story cards, gallery and 2 product safety stories")

for r in classic["stories"]+classic["responsibility"]:
    check_path(r["sceneImage"])
    assert any(g["src"]==r["sceneImage"] and g["kind"]==r["sceneKind"] for g in data["galleries"])
    if r.get("archiveImage"):check_path(r["archiveImage"]["image"])
print("PASS: new scene images and source metadata in all 52 story cards")

origins=data["civilization"]["origins"]
assert len(origins["stages"])==23
check_path("BUSINESS-CIVILIZATION.html")
check_path(origins["map"])
check_path("credits.html#v37")
check_path("credits.html#v41")
check_path("credits.html#v42")
check_path("BUSINESS-CIVILIZATION.html#money-evolution")
for field in ("resilienceMap","tradeChart","moneyMap","moneyMechanism","moneyInclusion"):
    check_path(origins[field])
    assert any(g["src"]==origins[field] for g in data["galleries"])
for r in origins["stages"]:
    check_path(r["path"].replace(".md",".html"))
    check_path(r["image"])
    assert any(g["src"]==r["image"] for g in data["galleries"])
    for a in r["archives"]:
        check_path(a["image"])
        assert any(g["src"]==a["image"] for g in data["galleries"])
print("PASS: civilization origins chapter, 23 historical cards and supporting archives")


edition=data["visualEdition"]
assert edition["count"]==45 and edition["animations"]==12
assert len(data["visualUpgrades"])==54
assert len({r["poster"] for r in data["visualUpgrades"].values()})==45
assert len({r["animation"] for r in data["visualUpgrades"].values() if r["animation"]})==12
check_path(edition["cover"]);check_path(edition["index"]);check_path("credits.html#v38");check_path("credits.html#v39");check_path("VISUAL-ATLAS.html#visual-v39")
for old,r in data["visualUpgrades"].items():
    check_path(old);check_path(r["poster"])
    if r["animation"]:check_path(r["animation"])
print("PASS: V3.8 and V3.9 images, animations, original figures and visual atlas output")

ranking=data["civilization"]["ranking"]
assert ranking["count"]==91 and ranking["coreCount"]==62 and len(ranking["rows"])==91
for k in ("diagram","data","csv"): check_path(ranking[k])
check_path("README-RESEARCH-ARCHIVE.html")
for r in ranking["rows"]:
    check_path(r["detailPath"].replace(".md",".html"))
    check_path(r["path"].replace(".md",".html"))
    check_path(r["currentPath"].replace(".md",".html"))
print("PASS: ranked 91 evidence profiles, downloadable scores and core reading routes")

edition=data["civilization"]["selection"]
assert edition["count"]==63 and edition["recommendedCount"]==28
assert len(edition["groups"])==10 and all(g["count"]>0 for g in edition["groups"])
chosen=[slug for g in edition["groups"] for slug in g["slugs"]]
assert len(chosen)==len(set(chosen))==63 and set(chosen)=={r["slug"] for r in ranking["rows"] if r["featured"]}
assert len(edition["newStories"])==20
for r in edition["newStories"]:
    check_path(r["sceneImage"])
    check_path(r["path"].replace(".md",".html"))
    check_path(r["figure"])
    assert r["sceneKind"]=="原创历史场景复原"
    assert any(g["src"]==r["sceneImage"] for g in data["galleries"])
print("PASS: new classic stories, images, ten category groups, ranked and recommended counts")

assert ranking["featuredCount"]==63 and ranking["coreCount"]==62
assert set(next(g for g in edition["groups"] if g["id"]=="ai")["slugs"])=={"02-google","51-nvidia","52-openai"}
for row in edition["spotlights"]:
    check_path(row["sceneImage"])
    check_path(row["path"].replace(".md",".html"))
    check_path(row["originPath"].replace(".md",".html"))
check_path("credits.html#v46")
print("PASS: AI frontier story anchors and image, consistent distinct featured and score counts")

# V4.7: source and published SVGs share one style; generated Mermaid too.
from apple_diagrams import eligible, VERSION
vector=[p for p in OUT.rglob("*.svg") if eligible(p.relative_to(OUT))]
assert len(vector)>=1696,len(vector)
assert all(f'data-visual-system="{VERSION}"' in p.read_text(encoding="utf-8") for p in vector)
generated=list((OUT/"assets/diagrams").glob("*.svg"))
assert all(f'data-visual-system="{VERSION}"' in p.read_text(encoding="utf-8") for p in generated)
for f in ("money-inclusion","war-trade-evidence","money-mechanism","money-evolution","civilization-resilience"):
    check_path(f"history/civilization/origins-images/{f}.jpg")
    check_path(f"history/civilization/origins-images/{f}.svg")
check_path("VISUAL-STYLE.html")
print(f"PASS: Apple-inspired editorial visual system: {len(vector)} vector diagrams, {len(generated)} generated flowcharts; five new source masters")

book_edition=data["civilization"]["bookEdition"]
chapters=[c for part in book_edition["parts"] for c in part["chapters"]]
assert len(chapters)==len({c["slug"] for c in chapters})==20
assert len(book_edition["parts"])==5 and book_edition["featuredCount"]==63
assert {c["slug"] for c in chapters}<={r["slug"] for r in ranking["rows"] if r["featured"]}
check_path("BOOK.html#conclusion")
check_path("RESEARCH.html#conclusion")
for c in chapters:
    check_path("BOOK.html#chapter-"+str(c["number"]))
    check_path("BOOK.html#notes-"+str(c["number"]))
    check_path(c["narrative"]["cover"])
    assert c["narrative"]["title"] and c["narrative"]["teaser"]
print("PASS: story reader and separate archive")
check_path("history/civilization/book/editorial-standard.html")
check_path(book_edition["diagram"])
for c in chapters:
    check_path(c["path"].replace(".md",".html"))
    check_path(c["sceneImage"])
    check_path(c["diagram"])
    assert any(g["src"]==c["diagram"] for g in data["galleries"])
print("PASS: complete classic reading edition, chapter paths, images and gallery integration")

assert book_edition["decisionLabCount"]==20 and len(book_edition["spreads"])==5
for s in book_edition["spreads"]:
    check_path(s["path"].replace(".md",".html"))
    check_path(s["diagram"])
    assert any(g["src"]==s["diagram"] for g in data["galleries"])
check_path(book_edition["readerLab"].replace(".md",".html"))
check_path(book_edition["glossary"].replace(".md",".html"))
print("PASS: synthesis spread figure gallery and reader workbook paths")

assert book_edition["narrativeThreadCount"]==20 and book_edition["publication"]=="PRINT.html"
check_path("PRINT.html")
print_html=(OUT/"PRINT.html").read_text(encoding="utf-8")
assert print_html.count('<section class="sheet ')==300
assert print_html.count('class="sheet chapter-opening"')==20
assert print_html.count('class="sheet mechanism"')==20
assert print_html.count('class="sheet decision"')==20
for cls,n in {'exp-origin':23,'exp-people':20,'exp-growth':20,'exp-product':60,'exp-market':20,'exp-employee':20,'exp-profile':43,'exp-profiles-toc':2}.items():
    assert print_html.count('class="sheet '+cls+'"')==n,cls
for link in set(re.findall(r'(?:src|href)="([^"]+)"',print_html)):
    if link.startswith('#'):check_path('PRINT.html'+link)
    elif not link.startswith(('http:','https:')) and link!='business-empires-print.pdf':check_path(link)
for c in chapters:
    check_path("PRINT.html#chapter-"+str(c["number"]))
    assert c["sceneImage"] in print_html and c["diagram"] in print_html
print("PASS: continuous publication HTML, 20 chapters, 300 designed B5 pages and linked visual evidence")

# V6.1: every new print plate and every decision has a navigable reading route.
from generate_book_refinement import get_turns,get_plates
assert print_html.count('product-figure wide-plate')==18
for n in get_turns():
    check_path(f"PRINT.html#growth-{n}")
    check_path(f"history/civilization/book/turning-points.html#turning-{n:02d}")
for k,x in get_plates().items():
    check_path(x['image'])
    check_path(f"PRINT.html#product-{k}")
    check_path(f"history/civilization/book/wide-product-atlas.html#plate-{k}")
for name in ('business-laws','edition-61'):
    check_path(f"history/civilization/book/{name}.html")
print('PASS: V6.1 historical narratives, wide product plates and review links')
