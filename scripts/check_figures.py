#!/usr/bin/env python3
"""Check that every figure in the plugin's Markdown is stated on a greenai.guide page linked beside it.

For each paragraph, list item or table row that contains a number, the number must appear in the
Markdown copy (<page>/index.md) of at least one greenai.guide page linked in that same block.
Blocks with numbers but no greenai.guide link fail. Code blocks, inline code and URLs are ignored.
Prints how many figures were checked so a clean run with nothing checked is visible.
"""
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "greenai-guide"
FILES = sorted([*PLUGIN.glob("skills/*/SKILL.md"), *PLUGIN.glob("skills/*/references/*.md")])
# README.md is not checked: its numbers are versions, licence names and the Claude.ai upload limit, not green AI figures.
LINK = re.compile(r"https://greenai\.guide/[^\s)\]>\"'#]*")
NUM = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)(?![\w])")
# Numbers that are not factual claims: list markers handled separately; these are allowed anywhere.
ALLOWED = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"}
_cache: dict[str, str] = {}


def page_text(url: str) -> str:
    base = url.split("#")[0]
    if not base.endswith("/"):
        base += "/"
    if base not in _cache:
        req = urllib.request.Request(base + "index.md", headers={"User-Agent": "greenai-plugin-checks"})
        with urllib.request.urlopen(req, timeout=30) as r:
            _cache[base] = r.read().decode("utf-8")
    return _cache[base]


def blocks(text: str):
    """Yield paragraphs, list items (with their continuation lines), table rows and headings."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    text = re.sub(r"^---\n.*?\n---\n", "", text, flags=re.S)
    cur: list[str] = []
    for line in text.splitlines():
        s = line.strip()
        if not s:
            if cur:
                yield " ".join(cur)
            cur = []
        elif re.match(r"^([-*+]\s|\d+\.\s|\||#)", s):
            if cur:
                yield " ".join(cur)
            cur = [s]
            if s.startswith(("|", "#")):
                yield s
                cur = []
        else:
            cur.append(s)
    if cur:
        yield " ".join(cur)


def main() -> int:
    checked, failures = 0, []
    for f in FILES:
        if not f.exists():
            continue
        for b in blocks(f.read_text(encoding="utf-8")):
            links = LINK.findall(b)
            bare = re.sub(r"`[^`]*`", "", b)
            bare = re.sub(r"\]\([^)]*\)", "]", bare)
            bare = re.sub(r"https?://\S+", "", bare)
            bare = re.sub(r"^\d+\.\s", "", bare)
            nums = [n for n in NUM.findall(bare) if n not in ALLOWED]
            if not nums:
                continue
            pages = [page_text(u) for u in links]
            for n in nums:
                checked += 1
                alts = {n, n.replace(",", ""), n.replace(",", " ")}
                ok = any(re.search(r"(?<![\d.])" + re.escape(a) + r"(?![\d])", p) for a in alts for p in pages)
                if not ok:
                    failures.append(f"{f.relative_to(ROOT)}: {n!r} not found on linked page(s) {links or '(no greenai.guide link)'}\n    {b[:160]}")
    for x in failures:
        print("FAIL", x)
    print(f"figures checked: {checked}, failures: {len(failures)}")
    return 1 if failures or checked == 0 else 0


if __name__ == "__main__":
    sys.exit(main())
