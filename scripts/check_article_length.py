#!/usr/bin/env python3
"""Check that every company case has more than 1,000 Chinese narrative characters."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"
REQUIRED_HEADINGS = (
    "## 从起步到第一次转折",
    "## 核心产品、商业能力与文化",
    "## 灵魂人物和这段历史的边界",
    "## 经营故事的下一道考题",
)
CJK = re.compile(r"[\u4e00-\u9fff]")


def narrative_character_count(path: Path) -> int:
    count = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        text = line.strip()
        if text == "### 参考资料":
            break
        if (
            not text
            or text.startswith("#")
            or text.startswith("[目录]")
            or text.startswith("![")
            or text.startswith("<img")
            or text == "---"
            or text.startswith("|")
            or (text.startswith("*") and "Wikimedia Commons" in text)
            or (text.startswith("**[") and "](http" in text)
        ):
            continue
        count += len(CJK.findall(text))
    return count


def main() -> int:
    articles = sorted(CASES.glob("*.md"))
    failures = []
    for article in articles:
        text = article.read_text(encoding="utf-8")
        missing = [heading for heading in REQUIRED_HEADINGS if heading not in text]
        count = narrative_character_count(article)
        if count <= 1000 or missing:
            failures.append((article.name, count, missing))
    if failures:
        for name, count, missing in failures:
            print(f"FAIL {name}: {count} Chinese narrative characters; missing headings: {missing}")
        return 1
    counts = [narrative_character_count(article) for article in articles]
    print(f"PASS {len(articles)} articles; narrative characters range from {min(counts)} to {max(counts)}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
