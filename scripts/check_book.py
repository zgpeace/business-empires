"""Offline checks for the book. Length is an editorial choice."""
from pathlib import Path
from xml.etree import ElementTree
import re

root = Path(__file__).resolve().parents[1]
articles = sorted((root / "cases").glob("*.md"))
index = (root / "atlas/README.md").read_text()
assert len(articles) >= 50
for p in articles:
    s = p.read_text()
    assert f"../cases/{p.name}" in index, p
    assert f"](../atlas/{p.stem}.svg)" in s, p
    assert "](../images/" in s and "对照阅读" in s, p
    assert "### 参考资料" in s and "## 影像与资料" in s, p
    assert not re.search(r"^## [^\n]+\n+## ", s, re.M), p

svgs = list((root / "atlas").glob("*.svg"))
assert len(svgs) == len(articles) + 1
for p in svgs:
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
print(f"Verified {len(articles)} cases, {len(svgs)} route and overview diagrams, {links} local links")
