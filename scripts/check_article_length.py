#!/usr/bin/env python3
"""Check that every company case has more than 1,000 Chinese narrative characters."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"
LONG_FORM = {"01-amazon.md", "03-apple.md"}
CJK = re.compile(r"[\u4e00-\u9fff]")


def narrative_character_count(path: Path) -> int:
    count = 0
    fenced = False
    for line in path.read_text(encoding="utf-8").splitlines():
        text = line.strip()
        if text in {"### 参考资料", "## 影像与资料"}:
            break
        if text.startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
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
        text = re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", text)
        count += len(CJK.findall(text))
    return count


def main() -> int:
    articles = sorted(CASES.glob("*.md"))
    if len(articles) < 50 or LONG_FORM - {p.name for p in articles}:
        print("Missing articles")
        return 1
    errors = []
    completed = 0
    for article in articles:
        n = narrative_character_count(article)
        completed += n > 3000
        minimum = 3000 if article.name in LONG_FORM else 1000
        if article.name in LONG_FORM or n <= minimum:
            print(article.name, n, "required >", minimum)
        if n <= minimum:
            errors.append(article.name)
    print(f"Over 3000 narrative characters: {completed}/{len(articles)}")
    print(len(articles), "articles checked. Failures", errors)
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
