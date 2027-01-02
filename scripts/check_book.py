"""Offline checks for the book. Length is an editorial choice."""
from pathlib import Path
from xml.etree import ElementTree
import re

root = Path(__file__).resolve().parents[1]
articles = sorted((root / "cases").glob("*.md"))
index = (root / "atlas/README.md").read_text()
assert len(articles) >= 55
product_rows = 0
for p in articles:
    s = p.read_text()
    heading = "## 拳头产品与竞争对手"
    assert s.count(heading) == 1, p
    intro, section = s.split(heading)
    assert "[拳头产品与竞争对手](#拳头产品与竞争对手)" in intro.split("\n## ", 1)[0], p
    section = section.split("\n## ", 1)[0].strip()
    lead, separator, rest = section.partition("\n\n")
    table = rest.partition("\n\n")[0]
    assert separator and lead and not lead.startswith("|"), p
    lines = table.splitlines()
    assert len(lines) >= 3 and lines[0].startswith("| 产品或业务 |") and "对手" in lines[0], p
    assert lines[1] == "| --- | --- | --- |", p
    products = set()
    for line in lines[2:]:
        assert line.startswith("|") and line.endswith("|"), (p, line)
        cells = [cell.strip() for cell in line[1:-1].split("|")]
        assert len(cells) == 3 and all(cells), (p, line)
        assert cells[0] not in products, (p, line)
        products.add(cells[0])
    product_rows += len(products)
    for page in ("ARCHIVE.md", "outline.md", "videos.md", "atlas/README.md"):
        assert f"cases/{p.name}" in (root / page).read_text(), (page, p)
    assert f"../cases/{p.name}" in index, p
    assert f"](../atlas/{p.stem}.svg)" in s, p
    assert "](../images/" in s and "对照阅读" in s, p
    assert re.search(r"https://(?:www\.)?(?:youtube\.com|bilibili\.com)/", s) or ("**影像或档案：**" in s and "https://commons.wikimedia.org/wiki/File:" in s), p
    assert "### 参考资料" in s and "## 影像与资料" in s, p
    assert not re.search(r"^## [^\n]+\n+## ", s, re.M), p

svgs = list((root / "atlas").glob("*.svg"))
assert len(svgs) == len(articles) + 1
for p in svgs + list((root / "images").glob("*.svg")):
    ElementTree.parse(p)
links = 0
for p in root.rglob("*.md"):
    s = p.read_text()
    assert s.count("```") % 2 == 0, p
    for link in re.findall(r'\]\(([^)]+)\)|<img src="([^"]+)"', s):
        url = "".join(link)
        if url.startswith(("http:", "https:", "#", "mailto:")):
            continue
        assert (p.parent / url.split("#")[0]).is_file(), (p, url)
        links += 1
print(f"Verified {len(articles)} cases, {product_rows} product and competition rows, {len(svgs)} route and overview diagrams, {links} local links")

# Company profiles and gallery: all cases have the same minimum information.
gallery = (root / "companies/README.md").read_text()
profiles = 0
for p in articles:
    s = p.read_text()
    assert s.count("## 公司档案") == 1, p
    profile = s.split("## 公司档案", 1)[1].split("\n## ", 1)[0]
    for heading in ("### 主要产品与服务", "### 关键时间点", "### 商业亮点"):
        assert heading in profile, (p, heading)
    assert "**起点：" in profile, p
    assert profile.count('<img src="') == 2, p
    assert "标志来源" in profile and "图片来源" in profile, p
    assert f"../cases/{p.name}" in gallery, p
    profiles += 1
for p in (root / "logos").glob("*.svg"):
    ElementTree.parse(p)
print(f"Verified {profiles} company profiles and gallery entries")

# Product histories: dated and sourced, with repeatable SMART review.
product_index = (root / "products/README.md").read_text()
for p in articles:
    s = p.read_text()
    assert s.count("## 重量级产品成长史") == 1, p
    assert "[重量级产品成长史](#重量级产品成长史)" in s.split("\n## ", 1)[0], p
    history = s.split("## 重量级产品成长史", 1)[1].split("\n## ", 1)[0]
    assert "### SMART 产品选择与验收" in history, p
    assert re.search(r"2026-12-(?:30|31)", history) and re.search(r"https?://", history), p
    for label in ("Specific", "Measurable", "Achievable", "Relevant", "Time-bound"):
        assert label in history, (p, label)
    assert "最新核对节点" in s.split("## 公司档案", 1)[1].split("\n## ", 1)[0], p
    assert f"../cases/{p.name}#重量级产品成长史" in product_index, p
print(f"Verified {len(articles)} sourced product histories and SMART reviews")

# Independent product dossiers: stable links, distinct sections, visual reference, data and comparison.
dossier_total = dossier_images = dossier_diagrams = 0
for p in articles:
    dossier = root / "products" / p.name
    assert dossier.is_file(), p
    s = dossier.read_text()
    parts = re.split(r'<a name="(p\d+)"></a>', s)
    pairs = list(zip(parts[1::2], parts[2::2]))
    assert pairs and len({a for a, _ in pairs}) == len(pairs), p
    assert f"]({p.name})" in product_index, p
    assert f"](../products/{p.name})" in p.read_text(), p
    for anchor, story in pairs:
        assert f"](#{anchor})" in parts[0], (p, anchor)
        assert f"](../products/{p.name}#{anchor})" in p.read_text(), (p, anchor)
        for label in ("**背景与选择：**", "**成长故事：**", "**关键数据：**", "**竞争对手与验证：**", "**参阅资料：**"):
            assert story.count(label) == 1, (p, anchor, label)
        assert ('<img src="https://' in story) or ('```mermaid' in story) or ("原创产品机制示意图" in story and f"](../product-visuals/{p.stem}-{anchor}.svg)" in story) or (p.stem=="03-apple" and anchor=="p02" and "原创产品机制示意图" in story and "](../history/civilization/deep/story-illustrations/03-apple-1984.svg)" in story), (p, anchor)
        if '<img src="https://' in story:
            assert "图片出处：" in story, (p, anchor)
            dossier_images += 1
        else:
            assert "原创产品机制示意图" in story, (p, anchor)
            dossier_diagrams += 1
        dossier_total += 1
assert dossier_total >= 335, dossier_total
print(f"Verified {dossier_total} individual product stories, {dossier_images} linked images and {dossier_diagrams} original diagrams")

# Employee culture and career research: all cases have a linked, sourced dossier.
culture_index = (root / "culture/README.md").read_text()
culture_total = 0
for p in articles:
    dossier = root / "culture" / p.name
    assert dossier.is_file(), p
    s = dossier.read_text()
    assert re.search(r"2026-12-(?:30|31)", s) and len(re.findall(r"https?://", s)) >= 1, p
    for label in ("## 商业地位", "## 企业文化", "## 对员工好的地方", "## 晋升级别与职业发展", "## 晋升难度", "## 对员工不利", "## 综合判断", "## 参考资料"):
        assert label in s, (p, label)
    assert f"](../culture/{p.name})" in p.read_text(), p
    assert "[文化与员工发展](#企业文化商业地位与员工发展)" in p.read_text().split("\n## ", 1)[0], p
    assert f"]({p.name})" in culture_index and f"](../cases/{p.name})" in culture_index, p
    assert "公开信息程度：" in s and "SMART 方法核验" in s, p
    culture_total += 1
assert culture_total >= 55
print(f"Verified {culture_total} employee culture, career, benefits and risk dossiers")

# Compensation research: separate markets, evidence traceability, and CSV integrity.
import csv
compdir = root / "compensation"
comp_index = (compdir / "README.md").read_text()
with (compdir / "data.csv").open(encoding="utf-8-sig", newline="") as f:
    observations = list(csv.DictReader(f))
assert len(observations) >= 250
assert len({r["slug"] for r in observations}) >= 50
for row in observations:
    assert row["market"] in ("cn", "us") and row["unit"] and row["kind"], row
    assert row["url"].startswith("https://") and row["date"] and row["sourceType"], row
    assert any(row[k] for k in ("base", "bonus", "stock", "tc", "reported")), row
    assert (compdir / (row["slug"] + ".md")).is_file(), row
for p in articles:
    s = (compdir / p.name).read_text()
    for label in ("## 美国薪酬与不同职级", "## 中国大陆薪酬与不同职级", "## 福利、奖金及股票", "## 工作强度与平均晋升时间", "### 平均晋升实际耗时", "## 参考资料"):
        assert label in s, (p, label)
    assert re.search(r"2026-12-(?:30|31)", s) and f"]({p.name})" in comp_index, p
    assert f"](../compensation/{p.name})" in (root / "culture" / p.name).read_text(), p
print(f"Verified {len(articles)} compensation dossiers, {len(observations)} sourced observations and market separation")

# Career metrics: keep dates, population, evidence and interpretation separate from pay observations.
assert len(observations) >= 324
for file in ("same-role-benchmark.md", "work-and-promotion.md", "career-metrics.csv"):
    assert (compdir / file).is_file(), file
    assert file in comp_index, file
with (compdir / "career-metrics.csv").open(encoding="utf-8-sig", newline="") as f:
    career = list(csv.DictReader(f))
assert len(career) >= 34
for r in career:
    assert r["scope"] in ("cn", "us", "global", "group", "regional", "unspecified"), r
    assert (compdir / (r["slug"] + ".md")).is_file(), r
    assert r["url"].startswith("https://") and all(r[k] for k in ("period", "type", "value", "unit", "cohort", "limit", "evidence")), r
    if r["type"] == "actual_first_promotion_mean":
        assert r["unit"] == "月", r
assert "FY2026" in (compdir / "32-walmart.md").read_text()
assert "17个月" in (compdir / "32-walmart.md").read_text()
print(f"Verified {len(career)} career metrics and cross-market evidence chapters")

# Visual-first edition: all 55 original chapter mechanisms precede the story, with archives behind it.
visual_dir = root / "visuals"
visual_index = (visual_dir / "README.md").read_text()
visual_files = list(visual_dir.glob("*.svg"))
assert len(visual_files) >= 69
ns = {"s": "http://www.w3.org/2000/svg"}
for svg in visual_files:
    element = ElementTree.parse(svg).getroot()
    assert element.find("s:title", ns) is not None and element.find("s:desc", ns) is not None, svg
    assert element.get("viewBox"), svg
for p in articles:
    s = p.read_text()
    assert s.count("## 图解开场") == 1, p
    assert s.index("## 图解开场") < s.index("## 案例正文") < s.index("## 公司档案") < s.index("## 重量级产品成长史"), p
    block = s.split("## 图解开场", 1)[1].split("## 案例正文", 1)[0]
    assert f"](../visuals/{p.stem}.svg)" in block and "读图重点" in block and "带着问题读故事" in block, p
    assert "https://" in block and f"](../cases/{p.name}#图解开场)" in visual_index, p
for story_id, file in (("p05", "aws-s3.svg"), ("p06", "aws-ec2.svg"), ("p08", "aws-lambda.svg")):
    s = (root / "products/01-amazon.md").read_text().split(f'<a name="{story_id}"></a>', 1)[1].split('<a name="', 1)[0]
    assert f"](../visuals/{file})" in s, story_id
print(f"Verified {len(articles)} visual-first chapters and {len(visual_files)} original graphical explanations")

# Product-level visual stories: coverage, exact product anchors, source notes and chart semantics.
product_visual_dir = root / "product-visuals"
product_visual_index = (product_visual_dir / "README.md").read_text()
product_visual_files = list(product_visual_dir.glob("*.svg"))
assert len(product_visual_files) >= 95
decision_count = 0
for p in articles:
    s = (root / "products" / p.name).read_text()
    assert "../product-visuals/README.md" in s and "**本篇图解入口：**" in s, p
    sections = re.split(r'<a name="(p\d+)"></a>', s)
    studied = 0
    for anchor, story in zip(sections[1::2], sections[2::2]):
        name = f"{p.stem}-{anchor}.svg"
        if not (product_visual_dir / name).is_file():
            continue
        assert f"](../product-visuals/{name})" in story, (p, anchor)
        assert story.index("**场景引入（虚构示例）：**") < story.index("**背景与选择：**"), (p, anchor)
        assert "原创产品决策与成长图" in story and "起点资料：" in story, (p, anchor)
        assert f"](../products/{p.name}#{anchor})" in product_visual_index, (p, anchor)
        assert f"]({name})" in product_visual_index, name
        studied += 1
    assert studied > 0, p
    decision_count += studied
assert decision_count >= 85
for svg in product_visual_files:
    element = ElementTree.parse(svg).getroot()
    assert element.find("s:title", ns) is not None and element.find("s:desc", ns) is not None, svg
    assert element.get("viewBox") and f"]({svg.name})" in product_visual_index, svg
assert len(product_visual_files) - decision_count == 10
print(f"Verified {decision_count} product-decision visuals across {len(articles)} companies and 10 numerical/financial diagrams")

# Cross-company chapters: independent reading, accessible figures and traceable observations.
comparison = root / "comparisons"
comparison_index = (comparison / "README.md").read_text()
comparison_docs = sorted(comparison.glob("0[1-5]-*.md"))
comparison_figures = sorted((comparison / "figures").glob("*.svg"))
assert len(comparison_docs) == 5 and len(comparison_figures) == 19
for p in comparison_docs:
    s = p.read_text()
    assert f"]({p.name})" in comparison_index and "SMART" in s and "https://" in s, p
for p in comparison_figures:
    el = ElementTree.parse(p).getroot()
    assert el.find("s:title", ns) is not None and el.find("s:desc", ns) is not None, p
    assert el.get("viewBox") and f"](figures/{p.name})" in comparison_index, p
    assert sum(f"](figures/{p.name})" in d.read_text() for d in comparison_docs) == 1, p
with (comparison / "data.csv").open(encoding="utf-8-sig", newline="") as f:
    comparison_data = list(csv.DictReader(f))
assert len(comparison_data) == 78
assert len({r["topic"] for r in comparison_data}) == 5
source_text = (comparison / "sources.md").read_text()
for r in comparison_data:
    assert all(r.values()), r
    float(r["value"])
    assert r["url"].startswith("https://") and r["source_id"] in source_text and r["url"] in source_text, r
assert "comparisons/README.md" in (root / "README.md").read_text()
print(f"Verified {len(comparison_docs)} cross-company chapters, {len(comparison_figures)} diagrams and {len(comparison_data)} sourced observations")

# Business frameworks: map every case to an explicit reading question, check diagrams and evidence.
framework = root / "frameworks"
framework_index = (framework / "README.md").read_text()
framework_docs = sorted(framework.glob("0[1-6]-*.md"))
framework_figures = sorted((framework / "figures").glob("*.svg"))
assert len(framework_docs) == 6 and len(framework_figures) == 18
for p in framework_docs:
    s = p.read_text()
    assert f"]({p.name})" in framework_index and "SMART" in s and "https://" in s, p
    assert len(re.findall(r"!\[[^\]]+\]\(figures/[^)]+\.svg\)", s)) == 3, p
for p in framework_figures:
    el = ElementTree.parse(p).getroot()
    assert el.find("s:title", ns) is not None and el.find("s:desc", ns) is not None and el.get("viewBox"), p
    assert f"](figures/{p.name})" in framework_index, p
    assert sum(f"](figures/{p.name})" in d.read_text() for d in framework_docs) == 1, p
case_map = (framework / "case-map.md").read_text()
for p in articles:
    assert case_map.count(f"](../cases/{p.name})") == 1, p
    links = re.findall(r"\]\(../frameworks/(0[1-6]-[^)]+\.md)\)", p.read_text().split("\n## ", 1)[0])
    assert len(set(links)) == 2 and all((framework / n).is_file() for n in links), p
with (framework / "data.csv").open(encoding="utf-8-sig", newline="") as f:
    framework_data = list(csv.DictReader(f))
assert len(framework_data) == 58 and len({r["topic"] for r in framework_data}) == 6
framework_sources = (framework / "sources.md").read_text()
for r in framework_data:
    assert all(r.values()) and r["url"].startswith("https://") and r["source_id"] in framework_sources and r["url"] in framework_sources, r
    float(r["value"])
assert "SMART" in (framework / "worksheet.md").read_text() and "frameworks/README.md" in (root / "README.md").read_text()
print(f"Verified {len(framework_docs)} business models, {len(framework_figures)} original diagrams, {len(articles)} cross-linked company cases and {len(framework_data)} sourced observations")


# The root README is a curated, exactly fifty-entry visual story; archive remains exhaustive.
import json
curated = json.loads((root / "history/civilization50.json").read_text())
selected = [c for g in curated["groups"] for c in g["companies"]]
home = (root / "README-RESEARCH-ARCHIVE.md").read_text()
front = (root / "README.md").read_text()
assert len(selected) == len({c["slug"] for c in selected}) == 50
assert len(re.findall(r"^### \d{2}\. \[", home, re.M)) == 50
for c in selected:
    assert f"]({c['path']})" in home and f"]({c['diagram']})" in home, c
    assert (root / c['path']).is_file() and (root / c['diagram']).is_file(), c
    assert all(c.get(k) for k in ("why","past","present","future")), c
for g in curated["groups"]:
    ElementTree.parse(root / g["figure"])
ElementTree.parse(root / curated["overview"])
assert "ARCHIVE.md" in home and home.count("**未来可能影响什么：**") == 50
print("PASS: exactly 50 curated civilization stories, all with past, present, future and diagrams")

lessons=curated["lessons"]
assert len(lessons)==5 and {l["id"] for l in lessons}=={"computer","internet","laser","chip","ai"}
for lesson in lessons:
    md=(root/lesson["path"]).read_text()
    assert f"]({lesson['path']})" in home and f"]({lesson['diagram']})" in home
    assert "小实验" in md and "参考答案" in md and "查证与继续阅读" in md
    ElementTree.parse(root/lesson["diagram"])
print("PASS: five visual beginner lessons linked with explanations, exercises and answers")

# Founding-person coverage: full bilingual corporate names and cited biographical stories.
assert home.count("**英文名：**") == home.count("**创始人及关键人物：**") == 50
for c in selected:
    p=c["people"]
    assert all(p.get(k) for k in ("english","origin","founders","bio","story","lesson","path","source")), c
    file,anchor=p["path"].split("#",1)
    assert f'<a name="{anchor}"></a>' in (root/file).read_text(), p
    assert f"]({p['path']})" in home and p["source"].startswith("https://")
    if "quote" in p:
        assert all(p["quote"].get(k) for k in ("who","text","translation","note","url")), p
        assert p["quote"]["url"].startswith("https://")
assert sum("quote" in c["people"] for c in selected)==curated["founderOverview"]["quoteCount"]
ElementTree.parse(root/curated["founderOverview"]["diagram"])
print("PASS: 50 bilingual company and founder profiles; cited remarks or statements")

# Current business layer includes all 50, original source and a financial/organizational boundary.
assert home.count("**当前核心业务（")==home.count("**最近核实的经营节点：**")==50
for c in selected:
    r=c["current"]
    assert all(r.get(k) for k in ("status","business","products","latest","source","checked","path")),c
    assert r["source"].startswith("https://")
    file,anchor=r["path"].split("#",1)
    assert f'<a name="{anchor}"></a>' in (root/file).read_text()
    assert f"]({r['source']})" in home
assert "30亿" in next(c for c in selected if c["slug"]=="yahoo")["current"]["latest"]
assert "05-tencent" not in {c["slug"] for c in selected}
assert (root/"cases/05-tencent.md").is_file() and (root/"history/civilization/tencent-archive.md").is_file()
ElementTree.parse(root/curated["currentOverview"]["diagram"])
print("PASS: original 50 current business profiles and original sources")
portfolio=curated["portfolio"]
extensions=portfolio["extensions"]
audit=json.loads((root/portfolio["auditData"]).read_text())["records"]
assert len(extensions)==portfolio["additionalCount"]==41
assert len({r["slug"] for r in selected+extensions})==portfolio["selectedCount"]==91
assert len(audit)==len({r["slug"] for r in audit})==portfolio["recordCount"]==251
assert portfolio["archiveCount"]==len(articles)==235
assert len([r for r in audit if r["state"]=="重复档案"])==portfolio["duplicateCount"]==1
assert portfolio["dedupCount"]==portfolio["recordCount"]-portfolio["duplicateCount"]
assert {r["slug"] for r in audit if r["state"] in {"原深研","新增精选"}}=={r["slug"] for r in selected+extensions}
assert sum(f["count"] for f in portfolio["families"])==portfolio["selectedCount"]
assert sum(f["newCount"] for f in portfolio["families"])==portfolio["additionalCount"]
assert {r["slug"] for r in extensions} <= {p.stem for p in articles}
assert all((root/r["path"]).is_file() for r in audit)
assert all(r["representative"] in {c["slug"] for c in selected+extensions} for r in audit if r["representative"])
for r in extensions:
    for key in ("path","diagram","productPath","culture","pay"):
        assert (root/r[key]).is_file(),r
    assert r["source"].startswith("https://") and r["why"] and r["latest"]
    file,anchor=r["currentPath"].split("#")
    assert f'<a name="{anchor}"></a>' in (root/file).read_text()
    assert f"]({r['path']})" in home
for key in ("diagram","metricsDiagram"):
    ElementTree.parse(root/portfolio[key])
assert (root/portfolio["poster"]).is_file()
assert len(portfolio["metrics"])==len(portfolio["families"])==10
print("PASS: 91 selected research objects, 251 audited records, 41 additional source-linked profiles and three visual atlas assets")

# New selection: seven topics, 13 newly researched company chapters and 39 product stories.
assert len(curated["groups"])==7 and len(curated["newCompanies"])==14
assert len(curated["newProducts"])==44
for c in selected:
    if c["slug"] in curated["newCompanies"]:
        for key in ("path","products","culture","pay"):
            file=c[key].split("#")[0]
            assert (root/file).is_file(),file
for p in curated["newProducts"]:
    ElementTree.parse(root/p["diagram"])
    file,anchor=p["article"].split("#")
    assert f'<a name="{anchor}"></a>' in (root/file.replace(".html",".md")).read_text()
print("PASS: 14 researched company chapters and 44 separate product stories with diagrams")

# Deep atlas must cover all fifty selected firms without changing the selection size.
assert len(curated["deepTopics"]) == 4
assert {r["slug"] for r in curated["deepCoverage"]} == {c["slug"] for c in selected}
assert len(curated["deepCoverage"]) == 50
for t in curated["deepTopics"]:
    assert (root / t["path"]).is_file()
    assert f"]({t['path']})" in home
    for src in [t["preview"], *t["figures"]]:
        ElementTree.parse(root / src)
for c in selected:
    file,anchor=c["decision"].split("#")
    assert f'<a name="{anchor}"></a>' in (root / file).read_text()
print("PASS: 4 deep atlases, 50 anchored decision cases and original graphics")

# V3.1: quality gates for the evidence register and inquiry labs.
atlas=curated["atlas"]
slugs={c["slug"] for c in selected}
assert len(atlas["figures"])==6
assert len(atlas["decisionLab"])==50 and {r["slug"] for r in atlas["decisionLab"]}==slugs
assert len({r["question"] for r in atlas["decisionLab"]})==50
for r in atlas["decisionLab"]:
    assert all(r[k] for k in ("question","metric","stop","source","path")) and r["source"].startswith("https://")
    assert f'<a name="lab-{r["slug"]}"></a>' in (root/"history/civilization/deep/decisions.md").read_text()
assert len(atlas["cases"])==10 and len(atlas["metrics"])==4
for r in atlas["relations"]:
    assert r["a"] in slugs and r["b"] in slugs and r["status"] in ("已披露","能力依赖") and r["source"].startswith("https://")
assert len(atlas["relations"])==20 and sum(r["status"]=="已披露" for r in atlas["relations"])==15
for g in atlas["figures"]:
    x=ElementTree.parse(root/g["src"]).getroot()
    assert x.get("viewBox") and x.find("s:title",ns) is not None and x.find("s:desc",ns) is not None
    assert (root/g["path"]).is_file()
assert len(atlas["quiz"])==5
print("PASS: six new atlas diagrams, 20 scoped relationships, ten researched cases, 50 inquiry labs, four societal metrics")

# V3.2: each curated company must have exactly one historical anchor, social and ecosystem layer.
journey=json.loads((root/"history/civilization/deep/journey.json").read_text())
assert len(journey["eras"])==5 and len(journey["cards"])==50
assert {r["slug"] for r in journey["cards"]}==slugs
assert len({r["slug"] for r in journey["cards"]})==50
era_ids={e["id"] for e in journey["eras"]}
for c in journey["cards"]:
    assert c["era"] in era_ids and c["peer"] in slugs and c["peer"]!=c["slug"]
    assert c["source"].startswith("https://") and (root/c["path"]).is_file()
    assert all(c[k] for k in ("problem","bridge","role","impact","boundary","compare","milestone","stamp"))
    assert f'<a name="journey-{c["slug"]}"></a>' in (root/"history/civilization/deep/journey-cards.md").read_text()
assert len(journey["cases"])==12 and len({c["slug"] for c in journey["cases"]})==12
assert all(c["source"].startswith("https://") and c["slug"] in slugs for c in journey["cases"])
assert len(journey["outcomes"])==6 and all(m["source"].startswith("https://") and set(m["related"])<=slugs for m in journey["outcomes"])
assert len(journey["figures"])==8
for g in journey["figures"]:
    x=ElementTree.parse(root/g["src"]).getroot()
    assert x.get("viewBox") and x.find("s:title",ns) is not None and x.find("s:desc",ns) is not None
    assert (root/g["path"]).is_file()
for s in journey["sims"]:
    assert len(s["steps"])==4 and all(n>0 and slug in slugs for _,n,slug in s["steps"])
assert len(journey["sims"])==3
print("PASS: 5 history eras, 50 unique civilization cause cards, 8 original diagrams, 12 more turning points, 6 sourced social metrics and 3 teaching simulations")

assert len(journey["relations"])==8
for r in journey["relations"]:
    assert r["a"] in slugs and r["b"] in slugs and r["source"].startswith("https://")
assert home.count("[文明因果卡](history/civilization/deep/journey-cards.md#journey-")==50


# V3.4: 50 main cases and two extra nodes, each with a dedicated figure.
strategy=json.loads((root/"history/civilization/deep/strategy-atlas.json").read_text())
assert len(strategy["cases"])==50 and {r["slug"] for r in strategy["cases"]}==slugs
assert sum(r["edition"]=="V3.3 新篇" for r in strategy["cases"])==29
assert sum(len(r["relatedStories"]) for r in strategy["cases"])==2
assert len(strategy["patterns"])==5 and sum(p["count"] for p in strategy["patterns"])==50
assert all(p["count"]==sum(r["pattern"]==p["id"] for r in strategy["cases"]) for p in strategy["patterns"])
for r in strategy["cases"]:
    assert all(r[k] for k in ("title","person","problem","alternative","choice","evidence","impact","test","peer","sources"))
    assert r["peer"]!=r["slug"] and r["peer"] in slugs and all(x.startswith("https://") for x in r["sources"])
    for link in [r["path"],*[m["path"] for m in r["relatedStories"]]]:
        path,anchor=link.split("#",1)
        assert (root/path).is_file() and f'<a name="{anchor}"></a>' in (root/path).read_text()
    assert f'<a name="index-{r["slug"]}"></a>' in (root/"history/civilization/deep/strategy-atlas.md").read_text()
assert len(strategy["figures"])==3
for g in strategy["figures"]:
    node=ElementTree.parse(root/g["src"]).getroot()
    assert node.get("viewBox") and node.find("s:title",ns) is not None and node.find("s:desc",ns) is not None
    assert (root/g["path"]).is_file()
assert home.count("[长篇决策](history/civilization/deep/strategy-atlas.md#index-")==50
story_figures=set()
for r in strategy["cases"]:
    for item in [r,*r["relatedStories"]]:
        path,anchor=item["path"].split("#",1)
        body=(root/path).read_text().split(f'<a name="{anchor}"></a>',1)[1].split('<a name="',1)[0]
        figure=root/item["figure"]
        assert figure.is_file() and f"](story-illustrations/{figure.name})" in body, item["path"]
        node=ElementTree.parse(figure).getroot()
        assert node.get("viewBox") and node.find("s:title",ns) is not None and node.find("s:desc",ns) is not None
        story_figures.add(figure)
        if item.get("illustration"):
            pic=root/item["illustration"]
            assert pic.is_file() and f"](story-illustrations/{pic.name})" in body
assert len(story_figures)==52
assert home.index("写在最前面") < home.index("中学生也能读懂")
assert "PREFACE.md" in home and (root/"PREFACE.md").is_file()
for name in ("value-cooperation.svg","japan-wellbeing.svg"):
    assert name in (root/"PREFACE.md").read_text()
    assert (root/"history/civilization/deep/story-illustrations"/name).is_file()
print("PASS: 50 curated companies, 52 independent long decisions with 52 distinct diagrams, preface and 2 editorial illustrations")

# V3.5: exactly 50 core vignettes, one unique new diagram each and two external responsibility stories.
classic=json.loads((root/"history/civilization/deep/classic-stories.json").read_text())
assert len(classic["stories"])==50 and {r["slug"] for r in classic["stories"]}==slugs
assert len(classic["responsibility"])==2 and not ({r["slug"] for r in classic["responsibility"]}&slugs)
all_classics=classic["stories"]+classic["responsibility"]
assert len({r["figure"] for r in all_classics})==52
for r in all_classics:
    assert all(r[k] for k in ("title","story","risk","question","datum","source"))
    assert all(u.startswith("https://") for u in r["source"])
    path,anchor=r["path"].split("#",1)
    chapter=(root/path).read_text()
    assert f'<a name="{anchor}"></a>' in chapter
    section=chapter.split(f'<a name="{anchor}"></a>',1)[1].split('<a name="',1)[0]
    assert f"](classic-illustrations/{Path(r['figure']).name})" in section
    node=ElementTree.parse(root/r["figure"]).getroot()
    assert node.find("s:title",ns) is not None and node.find("s:desc",ns) is not None and node.get("viewBox")
    if r.get("illustration"):
        assert (root/r["illustration"]).is_file() and f"](classic-illustrations/{Path(r['illustration']).name})" in section
    else:
        assert f"]({r['path']})" in home and f"]({r['figure']})" in home
assert home.count("**经典故事｜")==50
print("PASS: 50 classic company stories, 52 original diagrams and 2 responsibility illustrations, no additional core seats")

# V3.6: each main story must have its own distinct scene and provenance.
assert len({r["sceneImage"] for r in all_classics})==52
assert len({(root/r["sceneImage"]).read_bytes() for r in all_classics})==52
for r in all_classics:
    assert r["sceneKind"] in ("历史档案","原创历史场景复原") and r["sceneCaption"] and r["sceneCredit"] and r["sceneSource"].startswith("https://") and r["sceneLicense"]
    pic=root/r["sceneImage"]
    assert pic.is_file() and pic.suffix==".jpg" and pic.read_bytes()[:2]==b"\xff\xd8" and pic.stat().st_size>10000
    chapter=(root/r["path"].split("#",1)[0]).read_text()
    assert f"](scene-images/{pic.name})" in chapter
    assert f"]({r['sceneImage']})" in home
    if r.get("archiveImage"):
        a=r["archiveImage"]
        assert (root/a["image"]).is_file() and a["source"].startswith("https://") and a["license"] and a["credit"]
print("PASS: 52 distinct historical scene photographs/artworks with individual provenance")
# Prevent a distinct supporting illustration from being referenced under the wrong filename.
for r in all_classics:
    chapter=(root/r["path"].split("#",1)[0]).read_text()
    if r.get("archiveImage"):
        pic=root/r["archiveImage"]["image"]
        assert pic.is_file() and f"](scene-images/{pic.name})" in chapter
    if r.get("contextImage"):
        pic=root/r["contextImage"]
        assert pic.is_file() and r.get("contextCaption") and f"](scene-images/{pic.name})" in chapter
print("PASS: archival and context image filenames match their story sections")

# V3.7: 23 independent historical stories, explicit provenance and opening placement.
origins=json.loads((root/"history/civilization/origins.json").read_text())
chapter=(root/"BUSINESS-CIVILIZATION.md").read_text()
assert home.index("## 序章｜") < home.index("## 写在最前面")
assert len(origins["stages"])==len({r["id"] for r in origins["stages"]})==23
assert len({r["image"] for r in origins["stages"]})==23
assert (root/origins["map"]).is_file()
node=ElementTree.parse(root/origins["map"]).getroot()
assert node.get("viewBox") and node.find("s:title",ns) is not None and node.find("s:desc",ns) is not None
for r in origins["stages"]:
    assert f'<a id="origin-{r["id"]}"></a>' in chapter and r["path"] in home
    assert (root/r["image"]).is_file() and (root/r["image"]).read_bytes()[:2]==b"\xff\xd8"
    assert f"]({r['image']})" in chapter and f"]({r['image']})" in home
    assert all(r[k] for k in ("story","decision","impact","risk","caption","imageSource","kind","sources"))
    assert all(url.startswith("https://") for _,url in r["sources"])
    for a in r["archives"]:
        assert (root/a["image"]).is_file() and a["license"] and a["credit"] and a["source"].startswith("https://")
        assert f"]({a['image']})" in chapter and a["source"] in (root/"credits.md").read_text()
assert {"egypt","bronze","rome","ww1","ww2"} <= {r["id"] for r in origins["stages"]}
for field in ("resilienceMap","tradeChart","moneyMap","moneyMechanism","moneyInclusion"):
    assert (root/origins[field]).is_file() and f"]({origins[field]})" in chapter and f"]({origins[field]})" in home
assert "1932年37" in chapter and "非实际贸易量" in chapter and "44国" in chapter
assert "野蛮人" in chapter and "东罗马" in chapter
assert {"money-account","money-coin","money-paper","money-bank","money-fiat","money-digital"} <= {r["id"] for r in origins["stages"]}
assert '<a id="money-evolution"></a>' in chapter and "1023" in chapter and "1971" in chapter and "账户拥有率" in chapter
print("PASS: 23 historical origin stories with scenes, archival provenance, source links and opposing evidence")


visuals=json.loads((root/"history/civilization/visual-upgrades.json").read_text())
vrows=visuals["diagrams"]
assert len(vrows)==24 and len({r["id"] for r in vrows})==24
assert len({old for r in vrows for old in r["legacy"]})==33
assert sum(bool(r["animation"]) for r in vrows)==9
assert len(set(visuals["sceneNames"]))==17
for name in visuals["sceneNames"]:
    assert (root/(visuals["sceneDir"]+name+".jpg")).read_bytes().startswith(b"\xff\xd8")
atlas=(root/"VISUAL-ATLAS.md").read_text()
for r in vrows:
    assert (root/r["poster"]).read_bytes().startswith(b"\xff\xd8") and r["poster"] in atlas
    assert (root/r["source"]).is_file()
    for old in r["legacy"]:assert (root/old).is_file()
    if r["animation"]:
        frames=(root/r["animation"]).read_bytes()
        assert frames.startswith(b"GIF8") and frames.count(b"\x21\xf9\x04")>=18
assert "VISUAL-ATLAS.md" in (root/"README.md").read_text()
print("PASS: V3.8 24 rich diagrams, 33 original aliases, 9 animated GIFs, 17 source scenes")


visuals39=json.loads((root/"history/civilization/visual-upgrades-v39.json").read_text())
vr39=visuals39["diagrams"]
assert len(vr39)==21 and len({r["id"] for r in vr39})==21
assert len({old for r in vr39 for old in r["legacy"]})==21
assert not ({old for r in vrows for old in r["legacy"]} & {old for r in vr39 for old in r["legacy"]})
assert sum(bool(r["animation"]) for r in vr39)==3
assert len(set(visuals39["sceneNames"]))==12
for name in visuals39["sceneNames"]:assert (root/(visuals39["sceneDir"]+name+".jpg")).read_bytes().startswith(b"\xff\xd8")
for r in vr39:
    assert (root/r["poster"]).read_bytes().startswith(b"\xff\xd8") and r["poster"] in atlas
    assert (root/r["source"].split("#")[0]).is_file()
    for old in r["legacy"]:assert (root/old).is_file()
    if r["animation"]:
        frames=(root/r["animation"]).read_bytes()
        assert frames.startswith(b"GIF8") and frames.count(b"\x21\xf9\x04")==28
pre=(root/"PREFACE.md").read_text()
assert "japan-life.jpg" in pre and "cooperation.jpg" in pre and "99.1%" in pre and "147.4" in pre
assert "japan-life.jpg" in home and "cooperation.jpg" in home
assert len(re.findall(r"^### \d{2}\. \[",home,re.M))==50
print("PASS: V3.9 21 rich diagrams, 12 original scene assets, 3 animated GIFs, revised Japan evidence and original 50 companies")

# Ranked reading edition: all 91 records retained, only the evidence-backed core featured.
ranking=curated["ranking"]
ranks=ranking["rows"]
assert len(ranks)==len({r["slug"] for r in ranks})==ranking["count"]==91
assert {r["slug"] for r in ranks}=={r["slug"] for r in selected+extensions}
assert sum(r["core"] for r in ranks)==ranking["coreCount"]==62
assert sum(r["stable"] for r in ranks)==ranking["stableCount"]==57
assert [r["score"] for r in ranks]==sorted((r["score"] for r in ranks),reverse=True)
assert sum(r["score"]>=82 for r in ranks)==ranking["coreCount"]
for i,r in enumerate(ranks):
    assert r["score"]==sum(r["contributions"].values())==sum(r["ratings"][m["id"]]*m["weight"]//5 for m in ranking["weights"])
    assert r["rank"]==(i+1 if not i or ranks[i-1]["score"]!=r["score"] else ranks[i-1]["rank"])
    assert r["reason"] and r["counterexample"] and r["source"].startswith("https://")
    f,anchor=r["detailPath"].split("#")
    assert f'<a name="{anchor}"></a>' in (root/f).read_text()
    if r["core"]: assert f"]({r['path']})" in front
assert "63个精选研究对象" in front and "README-RESEARCH-ARCHIVE.md" in front
assert (root/ranking["csv"]).is_file() and (root/ranking["data"]).is_file()
ElementTree.parse(root/ranking["diagram"])
print("PASS: 91 ranked evidence profiles; 62 selected and 57 robust across weights; legacy research preserved")

# V4.5: classified exactly 62 (all ties) with 29 list-only recommendations, new scene stories only where absent.
edition=curated["selection"]
assert edition["count"]==63 and edition["recommendedCount"]==28
assert len(edition["groups"])==10 and all(g["count"]==len(g["slugs"])>0 for g in edition["groups"])
grouped=[slug for g in edition["groups"] for slug in g["slugs"]]
assert len(grouped)==len(set(grouped))==63 and set(grouped)=={r["slug"] for r in ranks if r["featured"]}
assert {r["slug"] for r in ranks if r["rank"]<=60} | {"52-openai"} == set(grouped)
assert len(edition["newStories"])==20 and {s["slug"] for s in edition["newStories"]}==set(grouped)&{e["slug"] for e in extensions}
storytext=(root/edition["storyPath"]).read_text()
for row in edition["newStories"]:
    assert all(row[key] for key in ("title","actors","place","story","steps","products","impact","risk","sceneCaption"))
    assert row["source"][0].startswith("https://")
    assert (root/row["sceneImage"]).is_file()
    assert f'<a name="featured-{row["slug"]}"></a>' in storytext
    assert row["sceneImage"] in front
assert front.index("## 一、按十种能力") < front.index("## 二、继续推荐阅读") < front.index("## 四、商业文明影响力排名")
assert len([l for l in front.splitlines() if l.startswith("- [") and " · " in l and "详情与反例" in l])==28
print("PASS: ten categories cover 63 featured cases; 62 score-qualified plus OpenAI editorial exception; 28 recommendations; all 91 ranked")

# V4.6: preserve rank and score-qualified threshold; separate editorial exception from rank.
assert ranking["featuredCount"]==63 and ranking["editorialExceptions"]==["52-openai"]
assert edition["scoreSelectedCount"]==62 and edition["editorialExceptions"]==["52-openai"]
assert set(next(g for g in edition["groups"] if g["id"]=="ai")["slugs"])=={"02-google","51-nvidia","52-openai"}
assert "02-google" not in next(g for g in edition["groups"] if g["id"]=="network")["slugs"]
op=next(r for r in ranks if r["slug"]=="52-openai")
assert op["score"]==73 and op["rank"]==83 and not op["core"] and op["featured"]
assert sum(r["featured"] for r in ranks)==63
for row in edition["spotlights"]:
    assert (root/row["sceneImage"]).is_file()
    f,anchor=row["path"].split("#")
    assert f'<a name="{anchor}"></a>' in (root/f).read_text()
assert "AlphaFold 3" in front
print("PASS: AI frontier spotlight, 63 unique featured, OpenAI score unchanged, 28 recommendations")

# V4.7: design-system marker on all source diagrams, photos and logos excluded.
from apple_diagrams import eligible, VERSION, normalize_svg
vectors=[p for p in root.rglob("*.svg") if eligible(p.relative_to(root))]
assert len(vectors)>=1696,len(vectors)
for p in vectors:
    source=p.read_text(encoding="utf-8")
    assert f'data-visual-system="{VERSION}"' in source,p
    assert normalize_svg(source,p.relative_to(root))==source,p
assert "VISUAL-STYLE.md" in front
assert (root/"VISUAL-STYLE.md").is_file()
print(f"PASS: {len(vectors)} repository vector diagrams in the shared visual system")

# V4.8: a durable reading route, distinct from unchanged selection and rank.
book_edition=json.loads((root/"history/civilization/book/book.json").read_text())
core_chapters=[c for p in book_edition["parts"] for c in p["chapters"]]
assert book_edition["count"]==20 and book_edition["featuredCount"]==63 and len(book_edition["parts"])==5
assert [c["number"] for c in core_chapters]==list(range(1,21))
assert len({c["slug"] for c in core_chapters})==20
assert {c["slug"] for c in core_chapters}<=set(grouped)
assert {c["family"] for c in core_chapters}=={g["title"] for g in edition["groups"]}
from story_edition import read as read_manuscript
narratives,closing,about=read_manuscript()
assert len(narratives)==20 and len(closing)>1 and len(about)>1
for index,tokens in {1:("罗巴克","十三只箱子","月光社","鸭塘"),4:("温顿","塞尔登","福特","旅行版"),14:("保罗","书法","NeXT","皮克斯","停车场","牛顿")}.items():
    assert all(t in narratives[index-1]["body"] for t in tokens)
reading=(root/"RESEARCH.md").read_text()
assert "BOOK.md" in front and front.index("## 经典阅读版") < front.index("## 一、按十种能力")
assert "沙利度胺" in reading and "泰诺" in reading and "六条可迁移的商业规律" in reading
ElementTree.parse(root/book_edition["diagram"])
for c in core_chapters:
    article=(root/c["path"]).read_text()
    assert f"]({c['path']})" in reading
    assert all(h in article for h in ("## 当时有什么难题？","## 为什么选择这条路？","## 它改变了谁的生活？","## 反面案例与边界","## 可迁移的商业规律","## 读者思考","## 证据与延伸阅读","**可核验证据：**")),c
    assert len(article)>800 and article.count("https://")>=3 and article.count("![")>=2,c
    assert c["sceneKind"] in article and (root/c["sceneImage"]).is_file()
    ElementTree.parse(root/c["diagram"])
print("PASS: 20 unique reading chapters in five parts, ten categories, 21 individual and overview figures, all 63 featured and 91 rankings retained")

# V4.9: twenty evidence-based counterfactual labs, five distinct synthesis spreads and reader materials.
assert book_edition["decisionLabCount"]==20 and len(book_edition["spreads"])==5
assert [x["part"] for x in book_edition["spreads"]]==[1,2,3,4,5]
assert [n for x in book_edition["spreads"] for n in x["chapterNumbers"]]==list(range(1,21))
for c in core_chapters:
    article=(root/c["path"]).read_text()
    for heading in ("历史决策复盘","备选路线 A","实际路线 B","成立条件","可核验的历史结果","如果换一条路，如何检验","决策复盘依据"):
        assert heading in article,(c["slug"],heading)
    assert "教学反事实" in article
for s in book_edition["spreads"]:
    assert (root/s["path"]).is_file() and (root/s["diagram"]).is_file() and s["path"] in reading and s["diagram"] in reading
    ElementTree.parse(root/s["diagram"])
    assert "证据与口径" in (root/s["path"]).read_text()
for key in ("readerLab","glossary"):
    assert (root/book_edition[key]).is_file() and book_edition[key] in reading
assert "真实独立读者盲测尚未开展" in (root/book_edition["readerLab"]).read_text()
for slug in ("66-ibm","illumina"):
    c=next(c for c in core_chapters if c["slug"]==slug)
    assert c["sceneImage"].startswith("history/civilization/book/scenes/") and "原创历史场景复原"==c["sceneKind"]
print("PASS: 20 decision labs, five synthesis spreads, two new attributed scene illustrations and reader materials")

assert book_edition["narrativeThreadCount"]==20 and book_edition["publication"]=="PRINT.html"
for c in core_chapters:
    article=(root/c["path"]).read_text()
    assert "从今天的生活想起" in article and "## 故事的下一站" in article
assert len([line for line in (root/"history/civilization/book/narrative-threads.txt").read_text().splitlines() if line and not line.startswith("#")])==20
print("PASS: twenty narrative threads, chapter transitions and publication manifest")

# V6: exactly 20 chapters * 3 products, without changing the canonical selection.
from publication_expanded import ED, CUSTOM
assert set(ED)=={c["slug"] for c in core_chapters}
assert all(len(v["products"])==len(set(v["products"]))==3 for v in ED.values())
assert (root/"history/civilization/book/expanded-edition.md").is_file()
print("PASS: 20 × 3 expanded product stories selected; 63/91 canonical scope retained")

# V6.1: decision source coverage and full-width product masters.
from generate_book_refinement import get_turns,get_plates
from generate_product_plates import plates as expected_plates
turns=get_turns();plates=get_plates()
assert set(turns)==set(range(1,21))
assert len(plates)==18 and set(plates)==set(expected_plates)
for n,r in turns.items():
    assert all(r[k] for k in ('title','pressure','choice','outcome','source','url'))
    assert r['url'].startswith('https://')
    assert f'name="turning-{n:02d}"' in (root/'history/civilization/book/turning-points.md').read_text()
for k,x in plates.items():
    assert x['source'].startswith('https://') and x['desc'] and x['foot']
    assert (root/x['image']).read_text()==expected_plates[k]['svg']
    assert f'name="plate-{k}"' in (root/'history/civilization/book/wide-product-atlas.md').read_text()
assert len(re.findall(r'^## 0[1-8]｜', (root/'history/civilization/book/business-laws.md').read_text(),re.M))==8
for name in ('turning-points.md','wide-product-atlas.md','business-laws.md','edition-61.md'):
    assert (root/'history/civilization/book'/name).is_file()
print('PASS: 20 sourced historical turning points, 18 distinct wide product plates, eight falsifiable commercial principles')
