# Changelog

All notable changes to this plugin are listed here. Versions follow [Semantic Versioning](https://semver.org/).

## 1.3.9 (2026-12-14)

- The Green AI Engineering Handbook (Christopher Dean, Practical AI Books, 2026) is now cited: a "Further reading for
  engineers" section in energy-efficient-ai-code, measure-ai-energy and right-size-ai, a line in green-ai-review, and
  the READMEs list both books.

## 1.3.8 (2026-12-14)

- Fact-check corrections in step with the Green AI Guide: input tokens (not output) are deterministic for a fixed
  prompt and model; Epoch's pessimism stated in its author's own terms.

## 1.3.7 (2026-12-13)

- Caching advice says what an exact response cache is good for: it only hits identical requests, so it pays off for
  prompts the system builds from templates and rarely for free-text chat (energy-efficient-ai-code, right-size-ai),
  in step with the Green AI Guide's design-patterns and orchestration chapters.

## 1.3.6 (2026-12-11)

- Back to "Green AI Guide" in the skills: the plugin directory's policy check treats greenai.guide as a bare domain and
  refused 1.3.5. The Claude.ai zips still link the site and every cited page.

## 1.3.5 (2026-12-11)

- The skills name the site greenai.guide (the plugin directory's check accepts the name; still no web addresses in the
  skills). The Claude.ai zips link it.

## 1.3.4 (2026-12-11)

- The Claude.ai skill zips link every page and book the skills cite (and Green AI Guide itself), so they work without
  the MCP server. The plugin's own text is unchanged.

## 1.3.3 (2026-12-11)

- The licence text is kept at the repository root only; the plugin's README states the licences and links to it. No
  change to the skills.

## 1.3.2 (2026-12-10)

Last changes for the plugin directory's content rules.

- The review command describes the model clients and frameworks it looks for by name, without package names.
- The CI energy tests reference describes the benchmark command and budget file in prose; the comparison sketch has no
  imports; the job security notes avoid checkout and environment set-up wording.
- The licence file has no web addresses or domain names.

## 1.3.1 (2026-12-10)

More changes for the plugin directory's content rules.

- Code sketches use plain function calls and dictionary lookups instead of dotted names, and the observability
  reference describes the OpenTelemetry attributes in words (take the exact names from the conventions you pin).
  Dotted product and call names in the text are rephrased, and links to reference files use words as their text.
- Wording of the install and download family (fetch, runner, endpoint, HTTP, Docker, URL and similar) rephrased.
- The skills no longer carry a `license` field, the manifest no longer names its licence, and the plugin's README and
  licence file no longer name each other; the README states the licences.
- `scripts/check_policy.py` checks all of these.

## 1.3.0 (2026-12-10)

Changes for the plugin directory's content rules.

- Skills and references carry no web addresses, domains or email addresses. They name the site as Green AI Guide and
  cite its pages by title; to give a link, Claude looks the page up with the Green AI Guide MCP tools and cites the
  address they return, never one from memory. The book is cited by title, author and publisher.
- The plugin README lists the cited pages with their addresses under "Sources and links", with the book links.
  `sources.json` at the top of the repository maps every cited title to its page for the figure check.
- Wording that the rules flag (install steps, configuration words, command-line options, a variable) rephrased.
- The plugin folder has its own short licence file covering only what is in it.
- New `scripts/check_policy.py` checks the plugin folder against those rules. The review eval now runs with the real
  MCP server, so its links come from the tools.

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
