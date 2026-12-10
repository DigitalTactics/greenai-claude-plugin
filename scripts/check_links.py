#!/usr/bin/env python3
"""Check that every http(s) URL in the plugin's text files returns 200 (after redirects)."""
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "dist", "node_modules", "evals"}
URL = re.compile(r"https?://[^\s)\]>\"'`]+")
# Not pages: endpoints that answer POST only, or examples.
IGNORE = {"https://greenai.guide/mcp"}


def files():
    for p in ROOT.rglob("*"):
        if p.is_file() and not SKIP_DIRS & set(p.relative_to(ROOT).parts) and p.suffix in {".md", ".json", ".yaml", ".yml"}:
            yield p


def status(url: str) -> int:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (greenai-plugin-checks)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def main() -> int:
    urls = set()
    for f in files():
        for u in URL.findall(f.read_text(encoding="utf-8")):
            u = u.rstrip(".,;:")
            if u not in IGNORE and "github.com/DigitalTactics/greenai-claude-plugin" not in u:
                if u.startswith("https://claude.ai/"):   # behind a sign-in and bot check: refuses scripts with 403
                    continue
                urls.add(u.split("#")[0])
    with ThreadPoolExecutor(8) as ex:
        results = dict(zip(sorted(urls), ex.map(status, sorted(urls))))
    bad = {u: s for u, s in results.items() if s != 200}
    for u, s in bad.items():
        print(f"FAIL {s} {u}")
    print(f"urls checked: {len(results)}, failures: {len(bad)}")
    return 1 if bad or not results else 0


if __name__ == "__main__":
    sys.exit(main())
