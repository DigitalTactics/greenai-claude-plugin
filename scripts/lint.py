#!/usr/bin/env python3
"""Lint the plugin against the Agent Skills specification and the greenai.guide house style.

Spec (agentskills.io/specification): name 1-64 chars of a-z 0-9 and single hyphens, equal to the folder name;
description 1-1024 chars; only spec keys in portable skills; SKILL.md under 500 lines; references one level deep.
House style: no em or en dashes, no hype words, UK spellings, no attribution lines, never mention the sandpit.
Directory rules (Anthropic's plugin directory, unverified organisations): the submitted folder plugins/greenai-guide
holds only the manifest and icon, Markdown skills, README.md (licence text at the repository root); allowed-tools only Read, Grep, Glob, LS;
non-image files under 500 KiB in all; no download-and-execute shell patterns anywhere.
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "greenai-guide"
SAFE_TOOLS = {"Read", "Grep", "Glob", "LS"}
FIXED_FILES = {".claude-plugin/plugin.json", ".claude-plugin/icon.png", "README.md"}
PIPE_TO_SHELL = re.compile(r"(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(ba|z)?sh\b|iex\s*\(|invoke-expression", re.I)
SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
CLAUDE_CODE_KEYS = {"argument-hint", "disable-model-invocation", "user-invocable", "when_to_use"}
# Skills that only make sense inside Claude Code (not zipped for Claude.ai) may use Claude Code keys.
CLAUDE_CODE_ONLY = {"green-ai-review"}
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
HYPE = ["revolutionary", "game-changing", "game changer", "unlock", "harness the", "harnessing", "delve", "landscape", "leverage",
        "seamless", "cutting-edge", "empower", "supercharge", "groundbreaking"]
US = ["optimiz", "behavior", "center", "color", "analyz", "organiz", "minimiz", "maximiz", "prioritiz", "utiliz",
      "summariz", "standardiz", "quantiz", "favor", "license "]
BANNED = ["sandpit", "co-authored-by", "generated with", "—", "–"]
TEXT_FILES = [p for p in ROOT.rglob("*") if p.is_file() and p.suffix in {".md", ".json", ".yaml", ".yml"}
              and not {".git", "dist", "results"} & set(p.relative_to(ROOT).parts)]


def check_skill(d: Path, errors: list[str]) -> None:
    f = d / "SKILL.md"
    if not f.exists():
        errors.append(f"{d.name}: no SKILL.md")
        return
    text = f.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{d.name}: no YAML frontmatter")
        return
    fm = yaml.safe_load(m.group(1))
    name, desc = fm.get("name", ""), fm.get("description", "")
    if not NAME.match(name) or len(name) > 64:
        errors.append(f"{d.name}: bad name {name!r}")
    if name != d.name:
        errors.append(f"{d.name}: name {name!r} does not match folder")
    if not (1 <= len(desc) <= 1024):
        errors.append(f"{d.name}: description length {len(desc)} (1-1024)")
    if "<" in desc or ">" in desc:
        errors.append(f"{d.name}: angle brackets in description")
    if "use when" not in desc.lower() and d.name not in CLAUDE_CODE_ONLY:
        errors.append(f"{d.name}: description does not say when to use it")
    allowed = SPEC_KEYS | (CLAUDE_CODE_KEYS if d.name in CLAUDE_CODE_ONLY else set())
    extra = set(fm) - allowed
    if extra:
        errors.append(f"{d.name}: frontmatter keys outside the spec: {sorted(extra)}")
    lines = text.count("\n")
    if lines >= 500:
        errors.append(f"{d.name}: SKILL.md has {lines} lines (spec: under 500)")
    for link in re.findall(r"\]\(((?!https?:)[^)#]+)", text):
        target = d / link
        if not target.exists():
            errors.append(f"{d.name}: broken relative link {link}")
        elif len(Path(link).parts) > 2:
            errors.append(f"{d.name}: reference more than one level deep: {link}")
    for ref in (d / "references").glob("*.md") if (d / "references").exists() else []:
        if ref.name not in text:
            errors.append(f"{d.name}: references/{ref.name} is not linked from SKILL.md")
        rlines = ref.read_text(encoding="utf-8").splitlines()
        if len(rlines) > 100 and not any("contents" in l.lower() for l in rlines[:15]):
            errors.append(f"{d.name}: references/{ref.name} is over 100 lines with no table of contents")
    tools = fm.get("allowed-tools")
    if tools is not None:
        listed = {t.strip() for t in (tools.split(",") if isinstance(tools, str) else tools)}
        if listed - SAFE_TOOLS:
            errors.append(f"{d.name}: allowed-tools beyond {sorted(SAFE_TOOLS)}: {sorted(listed - SAFE_TOOLS)}")
    print(f"skill {name}: description {len(desc)} chars, SKILL.md {lines} lines, keys {sorted(fm)}")


def check_plugin_folder(errors: list[str]) -> None:
    text_bytes = 0
    files = [p for p in PLUGIN.rglob("*") if p.is_file()]
    for p in files:
        rel = p.relative_to(PLUGIN).as_posix()
        if not (rel in FIXED_FILES or (rel.startswith("skills/") and p.suffix == ".md")):
            errors.append(f"plugin folder: file not allowed for submission: {rel}")
        if p.suffix != ".png":
            text_bytes += p.stat().st_size
            try:
                p.read_bytes().decode("utf-8")
            except UnicodeDecodeError:
                errors.append(f"plugin folder: not UTF-8: {rel}")
    if text_bytes >= 500 * 1024:
        errors.append(f"plugin folder: non-image files are {text_bytes} bytes (limit 500 KiB)")
    print(f"plugin folder: {len(files)} files, non-image {text_bytes} bytes")


def check_readmes(errors: list[str]) -> None:
    root = (ROOT / "README.md").read_text(encoding="utf-8")
    dev, lic = root.index("## Development"), root.index("## Licence")
    if (PLUGIN / "README.md").read_text(encoding="utf-8") != root[:dev] + root[lic:]:
        errors.append("plugins/greenai-guide/README.md does not match README.md (top part plus Licence)")


def check_style(errors: list[str]) -> None:
    for p in TEXT_FILES:
        if p.name == "lint.py":
            continue
        for i, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            low = line.lower()
            if PIPE_TO_SHELL.search(line):
                errors.append(f"{p.relative_to(ROOT)}:{i}: download-and-execute pattern")
            for w in BANNED:
                if w in low:
                    errors.append(f"{p.relative_to(ROOT)}:{i}: banned {w!r}")
            prose = re.sub(r"`[^`]*`|https?://\S+|\]\([^)]*\)", "", low)
            for w in HYPE:
                if re.search(r"\b" + re.escape(w), prose):
                    errors.append(f"{p.relative_to(ROOT)}:{i}: hype word {w!r}")
            if p.suffix == ".md":
                for w in US:
                    if re.search(r"\b\w*" + re.escape(w), prose):
                        errors.append(f"{p.relative_to(ROOT)}:{i}: US spelling {w!r}")


def main() -> int:
    errors: list[str] = []
    skills = sorted(d for d in (PLUGIN / "skills").iterdir() if d.is_dir())
    if not skills:
        errors.append("no skills found")
    for d in skills:
        check_skill(d, errors)
    check_plugin_folder(errors)
    check_readmes(errors)
    check_style(errors)
    print(f"files style-checked: {len(TEXT_FILES)}")
    for e in errors:
        print("FAIL", e)
    print(f"lint failures: {len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
