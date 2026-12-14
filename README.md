# greenai-guide: green AI practice for Claude Code and Claude

Skills, a review command and an MCP server that bring the green AI practice of [Green AI Guide](https://greenai.guide/)
into Claude. They help you get the same or better result from AI with fewer model calls, fewer tokens and smaller
models, and measure, report and buy AI honestly.

Green AI Guide is an independent, plain-English information hub on green AI, supported by Digital Tactics Ltd.

## What it does

| Part | What it is for |
|---|---|
| `right-size-ai` skill | Choosing the smallest adequate approach: plain code or classical ML before an LLM, small and task-specific models, routing, caching, batching, sparing use of reasoning modes, bounded tool-calling loops, shorter prompts and outputs. |
| `energy-efficient-ai-code` skill | Writing and reviewing code that calls or runs models efficiently: green AI design patterns, CPU or GPU inference, energy tests in CI, energy observability. |
| `measure-ai-energy` skill | Estimating and reporting AI energy, carbon and water honestly: ranges with sources, location-based and market-based emissions, no unsupported green claims. |
| `green-ai-procurement` skill | Supplier questions, evaluation criteria and contract clauses when buying AI, from the [AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/). |
| `/green-ai-review` command | Reviews the current project's AI use and reports prioritised, concrete suggestions with links to Green AI Guide pages. It does not change code unless you ask. |
| `greenai-guide` MCP server | Read-only tools over Green AI Guide: `answer_how_do_i`, `search_guides`, `find_courses`, `find_funding`, `find_phds`, `find_research`, `find_products`, `find_consultants`. |

Every figure in the skills is taken from a Green AI Guide page, named beside it and listed under "Sources and links"
below, and the skills tell Claude never to invent figures. When Claude gives you a link, it gets the page's address
from the MCP server rather than writing one from memory.

The plugin will be updated as more of Green AI Guide's practice can be written as skills, so new skills will be added
over time. Update the marketplace (`/plugin marketplace update greenai-guide`) to pick them up.

## Install in Claude Code

In a Claude Code session:

```text
/plugin marketplace add DigitalTactics/greenai-claude-plugin
/plugin install greenai-guide@greenai-guide
```

It is also in Claude's directories: the [greenai-guide plugin](https://claude.ai/customize/plugins/id/04f78c0a-322c-42ad-955c-4a08b450bbdd%40anthropic-plugin-directory?via=directory)
and the [Green AI Guide connector](https://claude.ai/directory/green-ai-guide) (the MCP server on its own).

Restart Claude Code afterwards. The skills load when a request matches them (for example "which model should I use for
this?" or "how much energy does this feature use?"); you can also call them as `/greenai-guide:right-size-ai` and so on.
Run the review with `/green-ai-review` (or `/greenai-guide:green-ai-review`), optionally followed by a path or a focus
such as "prompts".

If you used version 1.1.0 or earlier, when the plugin was called `greenai`, remove it
(`/plugin uninstall greenai@greenai-guide`), update the marketplace and add `greenai-guide` as above.

## Use the skills in Claude.ai or Claude Desktop

1. Get a skill zip from the [latest release](https://github.com/DigitalTactics/greenai-claude-plugin/releases/latest).
2. In Claude, open Capabilities, make sure Skills are switched on, and upload the zip. Skills need a plan with code
   execution switched on.
3. Upload each skill you want; they are independent.

Each zip holds the skill folder at its root. Claude.ai limits skill descriptions to 200 characters, so the zips use a
shorter description than the plugin does; the instructions are the same, and every page and book they cite is a link
to Green AI Guide, so they work without the MCP server.

## Use the MCP server on its own

The server is at `https://greenai.guide/mcp` (Streamable HTTP, no sign-in). In Claude.ai, Claude Desktop or Claude Code,
add it as a custom connector or remote MCP server with that address.

## The books

[*The Green AI Engineering Handbook: Patterns, measurement and code for AI that uses less energy*](https://greenai.guide/books/green-ai-engineering-handbook/)
by Christopher Dean (Practical AI Books, first edition 2026) is the engineers' book behind these skills: design
patterns, an energy-aware orchestration engine, energy observability, energy tests in CI, CPU against GPU inference and
the payback of AI-optimised code, with companion code. On [Amazon](https://www.amazon.co.uk/dp/B0HTZPP73M).

[*Green AI for Leaders: How to make the most of AI without costing the planet*](https://greenai.guide/books/green-ai-for-leaders/)
by Christopher Dean (Practical AI Books, an imprint of Digital Tactics Ltd, first edition 2026) is a plain-English book
for leaders and decision-makers, with no code. It covers the same ground from the leadership side: using AI where it
earns its place, right-sized AI, where AI runs, measuring what matters, buying AI, policy, reporting and honest claims,
and joules per answer. Its back matter has a maturity model, a checklist, supplier questions for tenders and an AI
climate risk register, and the code printed in the book opens a reader pack on Green AI Guide.

The ebook is out now (ISBN 978-1-996079-01-0); the paperback, Kindle and audiobook editions are coming. See the
[book page](https://greenai.guide/books/green-ai-for-leaders/) or get the ebook from
[all stores](https://books2read.com/u/MG10A8). The skills point to the relevant chapters under "Further reading for
leaders".

## Privacy

- The skills and the review command are instructions to Claude. They send nothing anywhere themselves.
- The MCP server is read-only and needs no sign-in: it serves Green AI Guide's public pages and directories and
  accepts only search words. Do not put confidential details in your questions to it. See the Green AI Guide
  [privacy notice](https://greenai.guide/privacy/).
- `/green-ai-review` reads your project's files in your Claude session. Only its search questions, if any, go to the
  Green AI Guide server.

## Sources and links

The main Green AI Guide pages and the books that the skills cite by title:

- [The Green AI Engineering Handbook](https://greenai.guide/books/green-ai-engineering-handbook/) (book page; [Amazon](https://www.amazon.co.uk/dp/B0HTZPP73M))
- [Green AI for Leaders](https://greenai.guide/books/green-ai-for-leaders/) (book page; ebook from [all stores](https://books2read.com/u/MG10A8))
- [A catalogue of green AI design patterns](https://greenai.guide/engineering/design-patterns/)
- [AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/)
- [Choose the right model for the job](https://greenai.guide/practice/choose-the-right-model/)
- [Efficient AI training and inference](https://greenai.guide/practice/efficient-training-and-inference/)
- [Green AI glossary](https://greenai.guide/glossary/)
- [Green AI hosting and data centres](https://greenai.guide/practice/hosting-and-data-centres/)
- [Green AI KPIs and OKRs: examples to measure and improve](https://greenai.guide/practice/green-ai-kpis-and-okrs/)
- [Honest green claims about AI](https://greenai.guide/practice/honest-green-claims/)
- [How do I account for the embodied carbon of AI hardware?](https://greenai.guide/how-do-i/account-for-embodied-carbon-of-ai-hardware/)
- [How do I ask an AI company for its energy figures?](https://greenai.guide/how-do-i/ask-an-ai-company-for-energy-figures/)
- [How do I batch AI requests to save energy?](https://greenai.guide/how-do-i/batch-ai-requests/)
- [How do I calculate a Software Carbon Intensity score for an AI feature?](https://greenai.guide/how-do-i/calculate-an-sci-score-for-an-ai-feature/)
- [How do I check a claim about AI's energy use?](https://greenai.guide/how-do-i/check-a-claim-about-ai-energy-use/)
- [How do I check whether my AI runs on renewable energy?](https://greenai.guide/how-do-i/check-whether-my-ai-runs-on-renewable-energy/)
- [How do I choose a smaller AI model?](https://greenai.guide/how-do-i/choose-a-smaller-ai-model/)
- [How do I choose a sustainable data centre or host for AI?](https://greenai.guide/how-do-i/choose-a-sustainable-data-centre-for-ai/)
- [How do I choose between retrieval and fine-tuning to save energy?](https://greenai.guide/how-do-i/choose-between-rag-and-fine-tuning/)
- [How do I cut the energy of serving a model in production?](https://greenai.guide/how-do-i/cut-the-energy-of-serving-a-model/)
- [How do I decide between running AI on my device or in the cloud?](https://greenai.guide/how-do-i/choose-between-device-and-cloud-ai/)
- [How do I decide whether classic machine learning will do instead of an LLM?](https://greenai.guide/how-do-i/choose-classical-ml-instead-of-an-llm/)
- [How do I decide whether I need AI for a task at all?](https://greenai.guide/how-do-i/decide-if-i-need-ai-for-a-task/)
- [How do I design AI features so they don't run when nobody needs them?](https://greenai.guide/how-do-i/design-ai-features-that-dont-run-needlessly/)
- [How do I estimate the energy of my AI API calls?](https://greenai.guide/how-do-i/estimate-energy-of-ai-api-calls/)
- [How do I estimate the water footprint of AI?](https://greenai.guide/how-do-i/estimate-the-water-footprint-of-ai/)
- [How do I find a task-specific model instead of using a general chatbot?](https://greenai.guide/how-do-i/find-a-task-specific-model/)
- [How do I find the carbon intensity of my electricity grid?](https://greenai.guide/how-do-i/find-grid-carbon-intensity-data/)
- [How do I get AI to write energy-efficient code?](https://greenai.guide/how-do-i/get-ai-to-write-energy-efficient-code/)
- [How do I know if an AI tool is green?](https://greenai.guide/how-do-i/know-if-an-ai-tool-is-green/)
- [How do I know when to use an AI "thinking" or reasoning mode?](https://greenai.guide/how-do-i/use-reasoning-modes-only-when-needed/)
- [How do I limit how much an LLM writes?](https://greenai.guide/how-do-i/limit-how-much-an-llm-writes/)
- [How do I make sense of PUE and WUE figures?](https://greenai.guide/how-do-i/understand-pue-and-wue/)
- [How do I make vector search and RAG more efficient?](https://greenai.guide/how-do-i/make-vector-search-and-rag-more-efficient/)
- [How do I measure the carbon footprint of training a model?](https://greenai.guide/how-do-i/measure-carbon-footprint-of-training-a-model/)
- [How do I measure the energy AI uses on my own computer or GPU?](https://greenai.guide/how-do-i/measure-energy-of-ai-on-my-own-computer/)
- [How do I pick a cloud region with low carbon?](https://greenai.guide/how-do-i/pick-a-low-carbon-cloud-region/)
- [How do I put sustainability into AI procurement?](https://greenai.guide/how-do-i/put-sustainability-into-ai-procurement/)
- [How do I quantise a model?](https://greenai.guide/how-do-i/quantise-a-model/)
- [How do I read an AI Energy Score rating?](https://greenai.guide/how-do-i/read-an-ai-energy-score-rating/)
- [How do I report AI emissions in our sustainability report?](https://greenai.guide/how-do-i/report-ai-emissions-in-a-sustainability-report/)
- [How do I report the energy use of my AI research?](https://greenai.guide/how-do-i/report-energy-use-in-a-research-paper/)
- [How do I route requests to smaller models?](https://greenai.guide/how-do-i/set-up-model-routing/)
- [How do I set a baseline to prove AI energy savings?](https://greenai.guide/how-do-i/set-a-baseline-for-ai-energy-savings/)
- [How do I speed up a large model with speculative decoding?](https://greenai.guide/how-do-i/use-speculative-decoding/)
- [How do I spot greenwashing in AI marketing?](https://greenai.guide/how-do-i/spot-greenwashing-in-ai-marketing/)
- [How do I stop AI efficiency gains being cancelled out by more use?](https://greenai.guide/how-do-i/stop-efficiency-gains-being-cancelled-out/)
- [How do I stop GPUs and notebooks sitting idle?](https://greenai.guide/how-do-i/stop-gpus-sitting-idle/)
- [How do I stop my chatbot resending the whole conversation?](https://greenai.guide/how-do-i/stop-resending-the-whole-conversation/)
- [How do I tell if a small AI model is good enough?](https://greenai.guide/how-do-i/tell-if-a-small-ai-model-is-good-enough/)
- [How do I track AI energy per task rather than in total?](https://greenai.guide/how-do-i/track-ai-energy-per-task/)
- [How do I use an AI coding assistant without a big footprint?](https://greenai.guide/how-do-i/use-an-ai-coding-assistant-with-a-smaller-footprint/)
- [How do I use caching to cut the energy of LLM calls?](https://greenai.guide/how-do-i/cache-llm-calls/)
- [How do I write prompts that use less energy?](https://greenai.guide/how-do-i/write-prompts-that-use-less-energy/)
- [How to add energy-efficiency testing to CI/CD](https://greenai.guide/engineering/ci-energy-testing/)
- [How to benchmark CPU versus GPU inference for energy](https://greenai.guide/engineering/cpu-vs-gpu-inference/)
- [How to build AI energy observability](https://greenai.guide/engineering/energy-observability/)
- [How to build an energy-aware AI orchestration engine](https://greenai.guide/engineering/orchestration-engine/)
- [How to calculate the energy payback of AI-optimised code](https://greenai.guide/engineering/energy-payback/)
- [How to measure the energy and carbon of AI](https://greenai.guide/practice/measure-ai-energy/)
- [Measurement is the bottleneck for green AI](https://greenai.guide/articles/measurement-is-the-bottleneck/)
- [Orchestration over generation](https://greenai.guide/articles/orchestration-over-generation/)
- [Sustainable AI procurement](https://greenai.guide/practice/sustainable-ai-procurement/)
- [Use AI efficiently: everyday habits](https://greenai.guide/practice/use-ai-efficiently/)

## Development

The plugin itself is in [plugins/greenai-guide](plugins/greenai-guide/): only its manifest and icon, the skills as
Markdown, a README and the licence, as Anthropic's plugin directory asks. Submit that folder to the directory. The
checks, evals and build scripts stay at the top of the repository. Inside that folder, only the README and LICENSE
carry web addresses: the skills cite Green AI Guide pages by title and get each page's address from the MCP server.
`scripts/check_policy.py` checks the folder against the directory's content rules.

```bash
python3 scripts/lint.py          # Agent Skills spec, house style and the directory's file rules
python3 scripts/check_policy.py  # the directory's content rules for plugins/greenai-guide
python3 scripts/check_links.py   # every URL returns 200
python3 scripts/check_figures.py # every figure appears on the Green AI Guide page cited beside it
python3 scripts/check_mcp.py     # the MCP server connects and each tool returns data
claude plugin validate plugins/greenai-guide --strict   # the plugin manifest and skills
claude plugin validate . --strict                       # the marketplace
bash scripts/run_evals.sh        # triggering, review and MCP evals, 3 runs each (uses model calls)
python3 scripts/build_dist.py    # dist/<skill>.zip for Claude.ai
```

The scripts need Python 3.10 or later and PyYAML. `plugins/greenai-guide/README.md` is this README without the Development
section; `scripts/lint.py` checks that the two match. To try the plugin from a clone, start Claude Code with the
plugin directory option pointing at `plugins/greenai-guide`.

## Licence

The plugin manifest is under the MIT License; the text, including the skills, is under CC BY 4.0, as Green AI
Guide's text is. The full licence text is in the [plugin's repository](https://github.com/DigitalTactics/greenai-claude-plugin). The skills are general information, not legal, financial or engineering advice.

Questions and corrections: hello@greenai.guide or an issue on the
[plugin's repository](https://github.com/DigitalTactics/greenai-claude-plugin/issues).
