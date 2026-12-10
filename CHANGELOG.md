# Changelog

All notable changes to this plugin are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## 1.2.0 (2026-12-10)

Changes for Anthropic's plugin directory.

- Renamed the plugin from `greenai` to `greenai-guide`. Install it as `greenai-guide@greenai-guide`, and remove the old
  `greenai` plugin if you had it (see [the README](README.md#install-in-claude-code)). Skills are now called as
  `/greenai-guide:<skill>`.
- The plugin now lives in `plugins/greenai-guide/` (manifest, icon, skills, README, licence); scripts, evals and this
  changelog stay at the top of the repository. The MCP server is declared in the plugin manifest instead of `.mcp.json`.
- `/green-ai-review` asks only for Read, Grep, Glob and LS. It no longer pre-approves `git ls-files` or the
  greenai.guide MCP tools, so Claude Code may ask before using them.
- `scripts/lint.py` also checks the directory's rules: allowed files in the plugin folder, allowed tools, size and no
  download-and-execute commands.

## 1.1.0 (2026-12-10)

- Skills: each of the four skills ends with "Further reading for leaders", pointing to the matching chapters of the
  book [*Green AI for Leaders*](https://greenai.guide/books/green-ai-for-leaders/) by Christopher Dean (Practical AI Books, 2026), with the
  ebook in [all stores](https://books2read.com/u/MG10A8).
- `/green-ai-review`: the report ends with a line pointing leaders to the book, with both links, for the governance side.
- README: a section on the book, and a note that new skills will be added as more of greenai.guide's green AI
  practice can be written as skills; updating the marketplace picks them up (see [the README](README.md#install-in-claude-code)).

## 1.0.0 (2026-12-10)

First release.

- Skills: `right-size-ai`, `energy-efficient-ai-code`, `measure-ai-energy`, `green-ai-procurement`, each grounded in
  greenai.guide pages and linking to them.
- Command: `/green-ai-review` reviews a project's AI use and reports prioritised suggestions without changing code.
- MCP server: the read-only greenai.guide server (`https://greenai.guide/mcp`), registered in `.mcp.json`.
- `dist/`: one zip per skill for upload to Claude.ai and Claude Desktop.
- Checks: spec and style lint, link check, figure check against greenai.guide, MCP check and a `claude plugin eval` suite.
