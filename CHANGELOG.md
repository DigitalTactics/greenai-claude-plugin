# Changelog

All notable changes to this plugin are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## 1.1.0 (2026-12-10)

- Skills: each of the four skills ends with "Further reading for leaders", pointing to the matching chapters of the
  book [*Green AI for Leaders*](https://greenai.guide/books/green-ai-for-leaders/) by Christopher Dean (Practical AI Books, 2026), with the
  ebook in [all stores](https://books2read.com/u/MG10A8).
- `/green-ai-review`: the report ends with a line pointing leaders to the book, with both links, for the governance side.
- README: a section on the book, and a note that new skills will be added as more of greenai.guide's green AI
  practice can be written as skills; update the marketplace (`/plugin marketplace update greenai-guide`) to get them.

## 1.0.0 (2026-12-10)

First release.

- Skills: `right-size-ai`, `energy-efficient-ai-code`, `measure-ai-energy`, `green-ai-procurement`, each grounded in
  greenai.guide pages and linking to them.
- Command: `/green-ai-review` reviews a project's AI use and reports prioritised suggestions without changing code.
- MCP server: the read-only greenai.guide server (`https://greenai.guide/mcp`), registered in `.mcp.json`.
- `dist/`: one zip per skill for upload to Claude.ai and Claude Desktop.
- Checks: spec and style lint, link check, figure check against greenai.guide, MCP check and a `claude plugin eval` suite.
