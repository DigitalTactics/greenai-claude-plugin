---
name: green-ai-procurement
description: "Writes the environmental part of an AI purchase: picks criteria proportionate to what is being bought, drafts supplier questions with marking guides, suggests contract clauses and optional reporting KPIs, and explains how to judge supplier answers (evidence versus claims, red flags). Based on the greenai.guide AI procurement criteria builder. Use when someone is buying, renewing or tendering for an AI API or model service, SaaS with AI features, custom AI development or consultancy, GPU hosting or cloud capacity, or AI hardware, or asks things like 'what should I ask AI vendors about sustainability', 'green AI tender questions', 'RFP sustainability criteria for AI', 'contract clause for AI energy reporting', 'how do I score supplier answers' or 'is this supplier's carbon neutral claim credible'. Not for estimating your own AI footprint (use measure-ai-energy) or choosing which model to build with (use right-size-ai)."
license: CC-BY-4.0
metadata:
  claude-ai-description: "Supplier questions, scoring and contract clauses for buying AI with green criteria, from the greenai.guide AI procurement criteria builder."
---

# Green AI procurement

Help the user put energy, carbon and water into an AI purchase so that the commitments survive the sales
conversation. Most of an organisation's AI footprint sits with its suppliers, and buying is where it has most
influence. Asking about energy is also a way of asking whether a service is well engineered: less computation
usually means lower cost and faster responses too.

Everything here follows the greenai.guide [AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/)
and the [sustainable AI procurement](https://greenai.guide/practice/sustainable-ai-procurement/) guide. Keep the wording
of questions and clauses faithful to those sources: you may shorten or adapt them to the purchase, but never strengthen
a claim, add a legal obligation that is not there, or invent a threshold.

## Ground rules

- **Never invent figures.** Do not supply benchmark values, "typical" energy per request or target percentages of
  your own. If the user wants a number, cite greenai.guide or the primary source it names, give ranges with their
  assumptions and boundary, and say when no reliable figure exists.
- **If the greenai.guide MCP tools are available** (`answer_how_do_i`, `search_guides`), call them to fetch the current
  page text before quoting any figure or rule; otherwise link the page. Use `find_products` or `find_consultants`
  only if the user asks for suppliers or advisers.
- **Not legal advice.** Say once, plainly, that the criteria are a starting point, not legal advice, and that the
  user's legal or procurement team should check clauses against the procurement law and policies that apply to them
  (public buyers must usually accept equivalent evidence to any standard they name).
- **Be proportionate.** A small SaaS renewal needs three or four questions, not a full tender pack.
- **Frame it as quality.** Efficient, well-measured services are better services. Do not moralise.

## Workflow

### Clarify the purchase

Ask only what you cannot infer:

- **What is being bought?** Map it to one or more of the builder's buying types:

  | Buying type (builder id) | Examples |
  |---|---|
  | AI API or model service (`api`) | Paying per request or per token for a hosted model |
  | Software or SaaS with AI features (`saas`) | Office suite, CRM or case management with AI built in |
  | Custom AI development or integration (`custom`) | A supplier builds, fine-tunes or integrates a system; use this for AI consultancy that delivers a system |
  | AI hosting, compute or cloud capacity (`hosting`) | GPUs, servers or cloud capacity for your own AI work |
  | AI hardware (`hardware`) | Servers, accelerators or devices you will own or lease |

  For advice-only consultancy (no system delivered), use the criteria that apply to all types plus the necessity
  and design questions, reworded as "how will your advice account for..."; say that this is an adaptation.
- **Scale and risk:** contract value and length, how many users or requests, whether it is a renewal.
- **Process:** formal tender (public or private), a quick quote, or a renewal conversation.
- **Reporting needs:** will anyone in the organisation actually use supplier figures (for example for CSRD, value-chain
  or net zero reporting)? If not, leave detailed KPIs off.
- **Functional unit:** what the service is counted in, such as per thousand requests, per document processed, per
  conversation or per user per month. Questions and clauses refer to it as "per [unit]".

### Choose an ambition level

Use the builder's three levels (each includes the ones before it):

- **Starter:** commitments, a self-declaration and a yearly improvement plan. For smaller or low-risk purchases.
- **Standard:** adds evidence about energy, carbon, water, hosting and efficiency. The sensible default for most
  AI contracts.
- **Leading:** adds independent evidence, lifecycle and embodied carbon, and lower-carbon location choices. For
  large or long contracts.

Detailed reporting (KPIs with a set unit, method, boundary and frequency) is a separate switch: on only when the
figures will be used.

### Select the criteria

The builder has four kinds of criterion: **minimum requirements** (pass/fail), **scored questions** (marked 0, 2, 3
or 4), **detailed reporting KPIs** and **contract clauses**. Each has a level and the buying types it applies to.
Include a criterion when its level is at or below the chosen level and it applies to at least one chosen type
(as the [builder](https://greenai.guide/tools/ai-procurement/) does). Read [references/supplier-questions.md](references/supplier-questions.md) for the full set with levels, types and
suggested weights, and [references/contract-clauses.md](references/contract-clauses.md) for the clauses.

When the user wants something minimal (a renewal email, a quick quote), start from these, which the procurement guide
suggests adding to any AI purchase:

- Energy and emissions per unit, with the method and boundary (`q-energy-per-unit`, or `q-measure-approach` at Starter).
- Location-based as well as market-based emissions (`q-location-market`).
- Available model sizes, routing and the option to choose a smaller model (`q-right-sizing`).
- For SaaS, whether AI features can be switched off (`q-defaults-optout`).

### Weight and score

- Sustainability gets a share of the total score set by the buyer or their policy; the builder splits that share
  across the included scored questions in proportion to each question's suggested weight (1 to 3, as shown in the
  [builder](https://greenai.guide/tools/ai-procurement/)). Even a modest weighting tells the market that energy and
  carbon matter. Do not propose a share yourself unless asked; if asked,
  present it as the buyer's choice.
- Mark each question 0, 2, 3 or 4 against its marking guide, then weighted score = score divided by 4, times the
  question's weight. See the marking scale and the [builder](https://greenai.guide/tools/ai-procurement/).
- Optional pass/fail minimums exist for some questions (listed in the questions reference). Use them only where a
  failure should exclude a bid.
- Score the quality of evidence, not just whether an answer exists. A refusal to give figures is itself useful
  information: record it and score it.

### Add contract clauses

Pick clauses that match the level and types. At Starter, include the annual report, improvement targets, claims and
(for services) exit clauses. At Standard, add data access, location, model choice, checks and (for hosting and
hardware) end of life. Tell the user to adapt them with their legal team.

### Judge the answers

When the user has supplier responses, read
[references/evaluating-answers.md](references/evaluating-answers.md) and apply it: distinguish measured, attributed
and estimated figures; check the boundary; separate location-based from market-based carbon; and treat company-wide
totals, net zero pledges and offsets as context, not evidence about the service.

### Point to the builder

For a ready-made pack (tender annex, supplier response form and evaluation sheet, as Word-compatible HTML, Markdown
or CSV), send the user to the [AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/). It runs
in the browser and sends nothing anywhere. The criteria are free to copy and adapt under the site's licence, with a
credit link to greenai.guide.

## Output format

Unless the user asks otherwise, produce:

- A one-line summary of the purchase, level and functional unit.
- **Minimum requirements** (pass/fail), each with the question text and the pass condition.
- **Scored questions**, each with the question, what a good answer looks like, red flags and its marking guide.
- **Detailed reporting KPIs** (only if switched on), with unit, method, boundary and frequency.
- **Contract clauses**, worded for the buyer to adapt.
- A note that this is not legal advice, and a link to the builder.

For a renewal or a quick check, compress this into a short list of questions the user can email.

## Quick checklist

- [ ] Functional unit defined for the service
- [ ] Energy and emissions per unit requested, with method and boundary
- [ ] Location-based and market-based figures both requested
- [ ] Regions, PUE and WUE of hosting sites requested (not for advice-only work)
- [ ] Model sizes, routing and opt-outs asked about
- [ ] Sustainability scored with an evidence standard, not a tick box
- [ ] Reporting, location, model-choice and claims clauses in the contract
- [ ] Annual review date set

## Reference files

- [references/supplier-questions.md](references/supplier-questions.md): read when selecting criteria or drafting
  questions. Every requirement, scored question and KPI, with level, types, weight and minimum.
- [references/contract-clauses.md](references/contract-clauses.md): read when drafting the contract annex, and for the
  laws and standards the criteria point to (EU AI Act, EU data-centre reporting, CSRD, UK public procurement rules).
- [references/evaluating-answers.md](references/evaluating-answers.md): read when marking responses or testing a
  supplier's green claim.

## Further reading on greenai.guide

- [AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/)
- [Sustainable AI procurement](https://greenai.guide/practice/sustainable-ai-procurement/)
- [How do I put sustainability into AI procurement?](https://greenai.guide/how-do-i/put-sustainability-into-ai-procurement/)
- [How do I ask an AI company for its energy figures?](https://greenai.guide/how-do-i/ask-an-ai-company-for-energy-figures/)
- [How do I know if an AI tool is green?](https://greenai.guide/how-do-i/know-if-an-ai-tool-is-green/)
- [How do I choose a sustainable data centre or host for AI?](https://greenai.guide/how-do-i/choose-a-sustainable-data-centre-for-ai/)
- [Green AI hosting and data centres](https://greenai.guide/practice/hosting-and-data-centres/)
- [How do I spot greenwashing in AI marketing?](https://greenai.guide/how-do-i/spot-greenwashing-in-ai-marketing/)
- [Green AI KPIs and OKRs: examples to measure and improve](https://greenai.guide/practice/green-ai-kpis-and-okrs/)
- [Honest green claims about AI](https://greenai.guide/practice/honest-green-claims/)

## Further reading for leaders

For managers and decision-makers, the book [*Green AI for Leaders*](https://greenai.guide/books/green-ai-for-leaders/) by Christopher Dean (Practical AI Books, 2026) covers buying AI with green criteria, in plain English, in the chapter "Buying AI" and the "Supplier questions for tenders" (with contract clauses) in its back matter (ebook from [all stores](https://books2read.com/u/MG10A8)).
