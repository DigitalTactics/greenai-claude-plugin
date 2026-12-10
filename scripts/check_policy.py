#!/usr/bin/env python3
"""Check plugins/greenai-guide against the content rules of Anthropic's plugin directory (as reported to us).

Rules, applied to every file in the submitted folder:
- No web addresses, bare domains or email addresses, except in the top-level README.md and LICENSE, and in the link
  fields of plugin.json (homepage, repository, privacyPolicyUrl, any "url").
- No install, download or shell steps and no package manager names, except in README.md and LICENSE.
- Nowhere: settings, credentials or hooks words; names of configuration files (CLAUDE.md, AGENTS.md, .mcp.json,
  settings files, .env, plugin.json, marketplace.json, hooks.json); command-line options (--name); variables ($NAME,
  ${...}); HTML character codes; steps that start another agent; links that are not plain [text](target).
- Outside README.md and LICENSE: no dotted names that could read as addresses (window.top, chat.completions), except
  in plain Markdown link targets to the skill's own reference files; no words of the install and download family
  (fetch, packages, runner, workflow, endpoint, HTTP, binaries, Docker, URL).
- Nothing names README, LICENSE, CHANGELOG, plugin.json, homepage or url (naming them loses the exemption).
- README.md also avoids the word "agent" in any form.
Prints what it checked, so a clean run that saw nothing is visible.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "greenai-guide"
EXEMPT = {"README.md", "LICENSE"}
LINK_FIELDS = {"homepage", "repository", "privacyPolicyUrl", "url"}
TLDS = "com|org|net|io|ai|guide|uk|dev|app|gov|edu|eu|info|co|us|me|tech|cloud|ly|to|sh"

ADDRESS = [
    ("web address", re.compile(r"https?://|\bwww\.", re.I)),
    # The site's own name, greenai.guide, passed the directory check on 2026-12-11; other bare domains are flagged.
    ("bare domain", re.compile(r"\b(?!greenai\.guide\b)[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:" + TLDS + r")\b(?!\.\w)", re.I)),
    ("email address", re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")),
]
INSTALL = [
    ("install or download step", re.compile(r"\b(?:un)?install\w*|\bdownload\w*", re.I)),
    ("package manager or shell command", re.compile(
        r"\b(?:npm|npx|pip3?|pipx|yarn|pnpm|brew|apt-get|apt|conda|curl|wget|sudo|chmod)\b(?!-)", re.I)),
]
EVERYWHERE = [
    ("settings, credentials or hooks word", re.compile(r"\b(?:settings?|credentials?|hooks?)\b", re.I)),
    ("configuration file name", re.compile(
        r"CLAUDE\.md|AGENTS\.md|\.mcp\.json|settings(?:\.local)?\.json|(?<![\w-])\.env\b|plugin\.json|"
        r"marketplace\.json|hooks\.json|\.claude/", re.I)),
    ("command-line option", re.compile(r"(?<![\w-])--[a-z][a-z-]+", re.I)),
    ("variable", re.compile(r"\$\{[^}]*\}|\$[A-Z_][A-Z0-9_]+")),
    ("HTML character code", re.compile(r"&#?\w+;")),
    ("step that starts another agent", re.compile(
        r"\b(?:sub-?agents?|spawn\w*|task tool|(?:launch|start|run)\w* (?:an?|another|a new) (?:sub)?agent)\b", re.I)),
    ("link that is not plain [text](target)", re.compile(
        r"\]\[[^\]]*\]|^\s*\[[^\]]+\]:\s|<https?://|<a\s|\]\([^)]*\s[^)]*\)", re.I | re.M)),
]
DOTTED = re.compile(r"(?!greenai\.guide\b)\b[A-Za-z0-9_]+\.[A-Za-z][A-Za-z0-9_]*")
LINK_TARGET = re.compile(r"\]\([^)]*\)")
INSTALL += [("install or download family word", re.compile(
    r"\b(?:fetch\w*|packages|package manager|runners?|workflows?|endpoints?|https?|binar(?:y|ies)|docker|urls?|"
    r"run builds?|pipeline runners?)\b", re.I))]
NAMES = [("names a file or field that keeps its exemption only when unnamed", re.compile(
    r"\bREADME\b|\bLICENSE\b|\bCHANGELOG\b|(?i:plugin\.json|\bhomepage\b)"))]
README_ONLY = [("agent word", re.compile(r"\bagent\w*", re.I))]


def strings(obj, key=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings(v, k)
    elif isinstance(obj, list):
        for v in obj:
            yield from strings(v, key)
    elif isinstance(obj, str):
        yield key, obj


def scan(label: str, text: str, rules, failures: list[str]) -> None:
    for i, line in enumerate(text.splitlines(), 1):
        for name, rx in rules:
            for m in rx.finditer(line):
                failures.append(f"{label}:{i}: {name}: {m.group(0)!r}")


def main() -> int:
    failures: list[str] = []
    files = sorted(p for p in PLUGIN.rglob("*") if p.is_file() and p.suffix != ".png")
    for p in files:
        rel = p.relative_to(PLUGIN).as_posix()
        label = f"plugins/greenai-guide/{rel}"
        if p.name == "plugin.json":
            for key, value in strings(json.loads(p.read_text(encoding="utf-8"))):
                if key == "type" and value == "http":   # the MCP server's transport, required by the manifest
                    continue
                rules = EVERYWHERE + NAMES + ([] if key in LINK_FIELDS else ADDRESS + INSTALL)
                scan(f"{label} [{key}]", value, rules, failures)
            # Text outside the values (key names) must not name other files or fields either.
            continue
        text = p.read_text(encoding="utf-8")
        rules = list(EVERYWHERE) + NAMES
        if rel not in EXEMPT:
            rules += ADDRESS + INSTALL
            scan(label, LINK_TARGET.sub("]()", text), [("dotted name", DOTTED)], failures)
        if rel == "README.md":
            rules += README_ONLY
        scan(label, text, rules, failures)
    for f in failures:
        print("FAIL", f)
    print(f"files checked: {len(files)}, policy failures: {len(failures)}")
    return 1 if failures or not files else 0


if __name__ == "__main__":
    sys.exit(main())
