#!/usr/bin/env python3
"""Build dist/<skill>.zip for each portable skill, for upload to Claude.ai (Settings > Capabilities > Skills).

Each zip holds the skill folder at its root (<skill>/SKILL.md, <skill>/references/...), as Claude.ai expects.
Claude.ai's upload help limits the description to 200 characters, while the Agent Skills specification allows
1024, so when a description is longer the zip copy uses the skill's metadata.claude-ai-description instead.
Claude Code-only skills (the review command) are not zipped.
"""
import re
import sys
import zipfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
CLAUDE_CODE_ONLY = {"green-ai-review"}
FIXED_TIME = (2026, 1, 1, 0, 0, 0)  # stable zips: same input, same bytes


def skill_md_for_upload(text: str) -> str:
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    fm = yaml.safe_load(m.group(1))
    if len(fm["description"]) > 200:
        short = (fm.get("metadata") or {}).get("claude-ai-description")
        if not short or len(short) > 200:
            raise SystemExit(f"{fm['name']}: description over 200 characters and no metadata.claude-ai-description under 200")
        fm["description"] = short
    head = yaml.safe_dump(fm, sort_keys=False, allow_unicode=True, width=10_000)
    return f"---\n{head}---\n" + text[m.end():]


def main() -> int:
    DIST.mkdir(exist_ok=True)
    for old in DIST.glob("*.zip"):
        old.unlink()
    built = 0
    for d in sorted(p for p in (ROOT / "plugins" / "greenai-guide" / "skills").iterdir() if p.is_dir() and p.name not in CLAUDE_CODE_ONLY):
        out = DIST / f"{d.name}.zip"
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(p for p in d.rglob("*") if p.is_file()):
                arc = f"{d.name}/{f.relative_to(d).as_posix()}"
                data = f.read_text(encoding="utf-8")
                if f.name == "SKILL.md":
                    data = skill_md_for_upload(data)
                info = zipfile.ZipInfo(arc, FIXED_TIME)
                info.compress_type = zipfile.ZIP_DEFLATED
                z.writestr(info, data)
        print(f"built {out.relative_to(ROOT)} ({out.stat().st_size} bytes)")
        built += 1
    return 0 if built else 1


if __name__ == "__main__":
    sys.exit(main())
