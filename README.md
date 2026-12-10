# greenai-guide: green AI practice for Claude Code and Claude

Skills, a review command and an MCP server that bring [greenai.guide](https://greenai.guide/)'s green AI practice into
Claude. They help you get the same or better result from AI with fewer model calls, fewer tokens and smaller models,
and measure, report and buy AI honestly.

greenai.guide is an independent, plain-English information hub on green AI, supported by Digital Tactics Ltd.

## What it does

| Part | What it is for |
|---|---|
| `right-size-ai` skill | Choosing the smallest adequate approach: plain code or classical ML before an LLM, small and task-specific models, routing, caching, batching, sparing use of reasoning modes, bounded agent loops, shorter prompts and outputs. |
| `energy-efficient-ai-code` skill | Writing and reviewing code that calls or runs models efficiently: green AI design patterns, CPU or GPU inference, energy tests in CI, energy observability. |
| `measure-ai-energy` skill | Estimating and reporting AI energy, carbon and water honestly: ranges with sources, location-based and market-based emissions, no unsupported green claims. |
| `green-ai-procurement` skill | Supplier questions, evaluation criteria and contract clauses when buying AI, from the [AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/). |
| `/green-ai-review` command | Reviews the current project's AI use and reports prioritised, concrete suggestions with links to greenai.guide. It does not change code unless you ask. |
| `greenai-guide` MCP server | Read-only tools over greenai.guide: `answer_how_do_i`, `search_guides`, `find_courses`, `find_funding`, `find_phds`, `find_research`, `find_products`, `find_consultants`. |

Every figure in the skills is taken from a greenai.guide page, which is linked beside it, and the skills tell Claude
never to invent figures.

The plugin will be updated as more of greenai.guide's green AI practice can be written as skills, so new skills will be
added over time. Update the marketplace (`/plugin marketplace update greenai-guide`) to pick them up.

## Install in Claude Code

In a Claude Code session:

```text
/plugin marketplace add DigitalTactics/greenai-claude-plugin
/plugin install greenai-guide@greenai-guide
```

Or from your shell:

```bash
claude plugin marketplace add DigitalTactics/greenai-claude-plugin
claude plugin install greenai-guide@greenai-guide
```

Restart Claude Code after installing. The skills load when a request matches them (for example "which model should
I use for this?" or "how much energy does this feature use?"); you can also call them as `/greenai-guide:right-size-ai` and
so on. Run the review with `/green-ai-review` (or `/greenai-guide:green-ai-review`), optionally followed by a path or a
focus such as `agents`.

To try it without installing, clone this repository and run `claude --plugin-dir ./greenai-claude-plugin/plugins/greenai-guide`.

If you installed version 1.1.0 or earlier, when the plugin was called `greenai`, uninstall it
(`/plugin uninstall greenai@greenai-guide`), update the marketplace and install `greenai-guide`.

## Use the skills in Claude.ai or Claude Desktop

1. Download a skill zip from the [latest release](https://github.com/DigitalTactics/greenai-claude-plugin/releases/latest)
   (or build them with `python3 scripts/build_dist.py`, which writes `dist/<skill>.zip`).
2. In Claude, open the Skills settings (Settings > Capabilities on most plans), make sure Skills are switched on, and
   upload the zip. Skills need a plan with code execution switched on.
3. Upload each skill you want; they are independent.

Each zip holds the skill folder at its root. Claude.ai limits skill descriptions to 200 characters, so the zips use a
shorter description than the plugin does; the instructions are the same.

## Use the MCP server on its own

The server is at `https://greenai.guide/mcp` (Streamable HTTP, no sign-in). In Claude Code:

```bash
claude mcp add --transport http greenai-guide https://greenai.guide/mcp
```

In Claude.ai or Claude Desktop, add it as a custom connector with that URL. More on the
[for AI agents](https://greenai.guide/for-ai-agents/) page.

## The book

[*Green AI for Leaders: How to make the most of AI without costing the planet*](https://greenai.guide/books/green-ai-for-leaders/) by Christopher Dean (Practical AI Books,
an imprint of Digital Tactics Ltd, first edition 2026) is a plain-English book for leaders and decision-makers, with no
code. It covers the same ground from the leadership side: using AI where it earns its place, right-sized AI, where AI
runs, measuring what matters, buying AI, policy, reporting and honest claims, and joules per answer. Its back matter
has a maturity model, a checklist, supplier questions for tenders and an AI climate risk register, and the code printed
in the book opens a reader pack on greenai.guide.

The ebook is out now (ISBN 978-1-996079-01-0); the paperback, Kindle and audiobook editions are coming. See the
[book page](https://greenai.guide/books/green-ai-for-leaders/) or get the ebook from [all stores](https://books2read.com/u/MG10A8). The
skills point to the relevant chapters under "Further reading for leaders".

## Privacy

- The skills and the review command are instructions to Claude. They send nothing anywhere themselves.
- The MCP server is read-only and unauthenticated: it serves greenai.guide's public pages and directories and accepts
  only search words. Do not put confidential details in your questions to it. See the greenai.guide
  [privacy notice](https://greenai.guide/privacy/).
- `/green-ai-review` reads your project's files in your Claude session. Only its search questions, if any, go to the
  greenai.guide server.

## Development

The plugin itself is in [plugins/greenai-guide](plugins/greenai-guide/): only its manifest and icon, the skills as
Markdown, a README and the licence, as Anthropic's plugin directory asks. Submit that folder to the directory. The
checks, evals and build scripts stay at the top of the repository.

```bash
python3 scripts/lint.py          # Agent Skills spec, house style and the directory's file rules
python3 scripts/check_links.py   # every URL returns 200
python3 scripts/check_figures.py # every figure appears on the greenai.guide page linked beside it
python3 scripts/check_mcp.py     # the MCP server connects and each tool returns data
claude plugin validate plugins/greenai-guide --strict   # the plugin manifest and skills
claude plugin validate . --strict                       # the marketplace
bash scripts/run_evals.sh        # triggering, review and MCP evals, 3 runs each (uses model calls)
python3 scripts/build_dist.py    # dist/<skill>.zip for Claude.ai
```

The scripts need Python 3.10 or later and PyYAML. `plugins/greenai-guide/README.md` is the top of this README up to
"Development", plus the licence section; `scripts/lint.py` checks that the two match.

## Licence

Code is under the MIT License; text is under CC BY 4.0, as greenai.guide's text is. See [LICENSE](LICENSE). The skills
are general information, not legal, financial or engineering advice.

Questions and corrections: hello@greenai.guide or an issue on this repository.
