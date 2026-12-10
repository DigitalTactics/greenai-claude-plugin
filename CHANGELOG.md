# Changelog

All notable changes to this plugin are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## 1.0.0 (2026-12-10)

First release.

- Skills: `right-size-ai`, `energy-efficient-ai-code`, `measure-ai-energy`, `green-ai-procurement`, each grounded in
  greenai.guide pages and linking to them.
- Command: `/green-ai-review` reviews a project's AI use and reports prioritised suggestions without changing code.
- MCP server: the read-only greenai.guide server (`https://greenai.guide/mcp`), registered in `.mcp.json`.
- `dist/`: one zip per skill for upload to Claude.ai and Claude Desktop.
- Checks: spec and style lint, link check, figure check against greenai.guide, MCP check and a `claude plugin eval` suite.
