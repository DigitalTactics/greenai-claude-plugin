#!/usr/bin/env python3
"""Check that every figure in the plugin's Markdown is stated on a Green AI Guide page cited beside it.

The skills cite pages by title in italics (*Page title*), with no web addresses; sources.json at the top
of the repository maps each title to its page. For each paragraph, list item or table row that
contains a number, the number must appear in the Markdown copy (<page>/index.md) of at least one page
cited in that same block. Blocks with numbers but no cited page fail. A title cited in a skill but
missing from sources.json fails too. Code blocks, inline code and URLs are ignored.
Prints how many figures were checked so a clean run with nothing checked is visible.
"""
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "greenai-guide"
FILES = sorted([*PLUGIN.glob("skills/*/SKILL.md"), *PLUGIN.glob("skills/*/references/*.md")])
# README.md is not checked: its numbers are versions, licence names and the Claude.ai upload limit, not green AI figures.
TITLES = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))["sources"]
CITE = re.compile(r"\*([^*]+)\*")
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
        text = f.read_text(encoding="utf-8")
        flat = text.replace("**", "")
        for t in re.findall(r"Green AI Guide(?::|'s|,| page)?\s*\*([^*]+)\*", flat) + re.findall(r"\*(How (?:do I|to) [^*]+)\*", flat):
            t = " ".join(t.split())
            if t not in TITLES:
                failures.append(f"{f.relative_to(ROOT)}: cited title not in sources.json: {t!r}")
        for b in blocks(text):
            links = [TITLES[" ".join(t.split())] for t in CITE.findall(b.replace("**", "")) if " ".join(t.split()) in TITLES]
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
