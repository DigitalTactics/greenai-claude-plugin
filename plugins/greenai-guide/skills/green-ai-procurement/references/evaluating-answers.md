# Evaluating supplier answers

How to mark responses and test green claims. Based on the greenai.guide
[AI procurement criteria builder](https://greenai.guide/tools/ai-procurement/) and the how-to pages linked below.

## Contents

- The marking scale
- Evidence ladder: claims versus evidence
- Checks to run on any figure
- Red flags by theme
- Refusals and "commercially sensitive"
- Comparing suppliers fairly

## The marking scale

The builder marks every scored question on the same scale, then applies the question's own guide
([builder](https://greenai.guide/tools/ai-procurement/)):

| Mark | Meaning |
|---|---|
| 0 | Not answered, or the answer does not address the question ([builder](https://greenai.guide/tools/ai-procurement/)) |
| 2 | Partly meets the need: some relevant detail, but important gaps ([builder](https://greenai.guide/tools/ai-procurement/)) |
| 3 | Meets the need: a clear, complete answer with evidence ([builder](https://greenai.guide/tools/ai-procurement/)) |
| 4 | Goes beyond the need: complete, evidenced and checkable, with a clear plan to improve ([builder](https://greenai.guide/tools/ai-procurement/)) |

Weighted score is the score divided by 4, times the question's weight ([builder](https://greenai.guide/tools/ai-procurement/)). Minimum requirements and KPIs are pass/fail.

## Evidence ladder: claims versus evidence

Prefer figures produced by a published method, with a stated boundary, that a third party could check
([sustainable AI procurement](https://greenai.guide/practice/sustainable-ai-procurement/)). From strongest to weakest:

- Independent evidence covering the service offered: a published benchmark result such as an AI Energy Score rating
  or MLPerf Power, a published Software Carbon Intensity (SCI) score, or third-party assurance of emissions reporting.
- Site-level figures already reported under a scheme (for example EU data-centre reporting), with the period stated.
- The supplier's own measured figures per unit, with method and boundary.
- Attributed or estimated figures, labelled as such, with the model or rule explained.
- A dated plan to provide figures.
- Company-wide totals, net zero pledges, offset purchases and awards: context only, not evidence about the service.

Most providers' own figures are self-reported and unverified; do not treat them as independent
([greenai.guide](https://greenai.guide/how-do-i/know-if-an-ai-tool-is-green/)).

## Checks to run on any figure

- **Per what?** Per request, per task, per user, per year. Company totals change with use and cannot be compared.
- **What boundary?** Accelerators only, whole servers, idle capacity, data-centre overhead (PUE), networking, hardware
  manufacture, water. A chips-only figure can be much lower than one that includes the server and the building.
- **Measured, attributed or estimated?** Each figure should be labelled.
- **Which carbon basis?** Location-based (the grid where the electricity was used) and market-based (after contracts
  and certificates) can differ greatly; ask for both. The SCI specification uses location-based figures and does not let
  certificates, power purchase agreements or offsets reduce the score
  ([greenai.guide](https://greenai.guide/how-do-i/check-whether-my-ai-runs-on-renewable-energy/)).
- **Which sites and period?** Site-level, annual, measured figures beat fleet averages, design values or best quarters.
- **Compared with what?** Watch for cherry-picked baselines, and for efficiency gains presented as reductions: a lower
  figure per query says nothing about total use, which may still be rising
  ([greenai.guide](https://greenai.guide/how-do-i/spot-greenwashing-in-ai-marketing/)).

Different boundaries explain much of the spread in published figures. For example, Google reports a median Gemini text
prompt at 0.24 Wh and explains what it counted, while Mistral AI's life-cycle assessment also counts hardware
manufacture and water ([greenai.guide](https://greenai.guide/how-do-i/ask-an-ai-company-for-energy-figures/)); neither is wrong, but they are not like for like
([greenai.guide](https://greenai.guide/how-do-i/know-if-an-ai-tool-is-green/)). Do not compare suppliers' figures until
the boundaries match.

## Red flags by theme

**Measurement and carbon** ([builder](https://greenai.guide/tools/ai-procurement/))

- Only company-wide totals or a net zero pledge; figures with no method or boundary.
- "We use renewable energy, so our emissions are zero."
- Only a market-based figure of zero; certificates from a different region or year, not disclosed.
- A per-unit figure only for the chips.

**Renewable energy claims**

- "100% renewable" usually means certificates or contracts matched to annual totals, which do not change what the local
  grid supplies at a given hour. Ask whether supply is matched hourly, local to the grid and additional
  ([greenai.guide](https://greenai.guide/how-do-i/check-whether-my-ai-runs-on-renewable-energy/)).
- "Carbon neutral" usually relies on offsets. Offsets and certificates are not energy figures.
- One company-wide claim assumed to apply to the region the buyer's work runs in.

**Hosting, PUE and water**

- Design PUE or best-site PUE presented as typical; a partial PUE for one hall presented as the site's; a fleet average
  presented as a site figure ([builder](https://greenai.guide/tools/ai-procurement/)).
- PUE below 1.0: PUE cannot go below 1.0. If a host counts reused heat, ask for heat reuse separately (ERE or ERF)
  ([greenai.guide](https://greenai.guide/practice/hosting-and-data-centres/)).
- For context, the Uptime Institute's 2026 survey put the average at 1.52, so a site well below the industry norm is
  worth asking about ([greenai.guide](https://greenai.guide/how-do-i/choose-a-sustainable-data-centre-for-ai/)).
  PUE also says nothing about whether servers do useful work.
- No water figures for sites in dry regions; "water positive" claims with no site figures.

**Models and efficiency**

- Generative AI used for everything, with no simpler alternatives considered.
- Only the largest model offered; no way to change the model later.
- Agents with no limits on steps or cost; "optimisation" claims with no detail.
- Refusal to name the models used.

**SaaS controls**

- AI features that cannot be switched off; generation running in the background for every user by default.

**Hardware**

- Hardware shredded by default rather than reused; peak performance quoted with no power figure; benchmarks that do
  not match the intended use; embodied emissions ignored "because we use renewable energy".

**Commitments and contract**

- No named person for the environmental information; a confirmation qualified until it means nothing.
- A carbon plan with only a pledge and no figures, or one more than two years old
  ([builder](https://greenai.guide/tools/ai-procurement/)).
- Targets only for company totals or only through offsets; no dates.
- Reporting "on request" only; usage data only as a PDF or a dashboard that cannot be exported.
- Model changes or workload moves without notice; exit fees not set in advance.
- Awards or rankings with no method; evidence that covers a different product.

## Refusals and "commercially sensitive"

Ask anyway, and score the answer. Questions accept estimates when they are labelled and the method is explained, and
the data-access clause lets the buyer receive account-level data in confidence. A refusal is itself useful information
when scoring bids. If the reply is vague, ask again at renewal and prefer suppliers who answer clearly.

For public-sector buyers: accept equivalent evidence to any named standard (for example an environmental management
system equivalent to ISO 14001) ([builder](https://greenai.guide/tools/ai-procurement/)).

## Comparing suppliers fairly

- Use the same functional unit and boundary for every bid; ask suppliers to restate if they differ.
- Score how well each supplier evidences its answer, not only the size of its number.
- A green host does not fix wasteful software: give credit for right-sizing, routing, caching and opt-outs as well as
  hosting.
- When a supplier quotes the EU AI Act, remember the energy documentation goes to regulators, not automatically to
  customers, so "we comply" is not an answer to the energy question.
