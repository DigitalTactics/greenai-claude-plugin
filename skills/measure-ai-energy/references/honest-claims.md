# Honest claims and greenwashing checks

Contents

- What makes a claim safe
- Rewrite patterns
- The rebound effect
- Rules by market (summary, not legal advice)
- Checking someone else's claim: six questions
- Greenwashing warning signs
- Reporting standard for public claims

## What makes a claim safe

A safe claim is specific, measured and comparable; a risky one is vague. Every claim should say:

- **What improved:** energy, emissions or water, per what unit.
- **Against what:** the baseline and when it was measured.
- **How:** measured or estimated, tool and boundary.
- **The limits:** what is left out, such as training or users' devices.

Keep the method, boundary and data on file ready to share. Quote a supplier's figure as theirs. Frame good results
as quality and good engineering, not as virtue.

## Rewrite patterns

| Risky or banned | Rewrite as |
|---|---|
| "Green AI", "eco-friendly AI", "sustainable AI" with nothing behind it | "Energy per [unit] fell [x] between [version] and [version], measured with [method] on [workload]" |
| "Carbon neutral" or "climate positive" based on offsets | Describe what was reduced; report offsets separately |
| "Zero-emission AI" because the host buys renewable certificates | "We report location-based and market-based emissions" |
| "Our AI saves the planet" | A specific benefit with the AI's own energy counted against the saving |
| An efficiency percentage with no baseline, workload or method | The same figure with baseline, workload, method and date |
| "Uses less energy" (per request) while use grows | Per-unit figure and total, side by side |

Patterns adapted from [greenai.guide](https://greenai.guide/practice/honest-green-claims/). Treat "X times more
efficient" with suspicion: it usually means the old version was very wasteful or the claim is spin, so show the
baseline. Using AI for a climate goal does not make the AI itself low-impact.

## The rebound effect

An efficiency gain is not a reduction if total use grows faster. Google reports a 33-fold fall in energy per median
Gemini text prompt over a year to May 2025, while the International Energy Agency's 2026 update projects data-centre
electricity use roughly doubling, from about 485 TWh in 2025 to about 950 TWh by 2030; both can be true at once
([greenai.guide](https://greenai.guide/practice/honest-green-claims/)).

So report totals beside per-unit figures, never present a per-request saving as an absolute reduction, and say
whether freed capacity was retired or filled with more work.

## Rules by market

Summary only. Tell the user to check the rules where the claim appears and take legal advice for significant
claims.

- **UK:** the Competition and Markets Authority's Green Claims Code sets six principles: truthful and accurate;
  clear and unambiguous; no omitted or hidden important information; fair and meaningful comparisons; full life
  cycle considered; substantiated. Since April 2025 the CMA can decide itself whether consumer law was broken and
  fine up to 10% of global turnover (or £300,000 if higher)
  ([greenai.guide](https://greenai.guide/practice/honest-green-claims/)).
- **EU:** Directive (EU) 2024/825 applies through national law from 27 September 2026, to consumer marketing. It
  bans generic environmental claims unless the trader can show recognised excellent environmental performance,
  claims of a neutral, reduced or positive climate impact based on offsetting, and sustainability labels not based
  on a certification scheme or set up by public authorities
  ([greenai.guide](https://greenai.guide/practice/honest-green-claims/)).
- **EU Green Claims Directive:** the proposal is not going ahead; the Commission's 2027 work programme lists it for
  withdrawal ([greenai.guide](https://greenai.guide/practice/honest-green-claims/)).
- **US:** the Federal Trade Commission's Green Guides (16 CFR Part 260, last revised in 2012) set out how claims
  should be qualified and substantiated; a review opened in December 2022, so check whether revised guides exist
  before relying on the old text ([greenai.guide](https://greenai.guide/practice/honest-green-claims/)).

Other markets have their own rules; specific, substantiated, complete claims are the common principle.

## Checking someone else's claim: six questions

Apply these to any figure, alarming or reassuring
([greenai.guide](https://greenai.guide/how-do-i/check-a-claim-about-ai-energy-use/)):

- **Per what?** Prompt, image, user, year? A large annual total can mean a small amount per use, and the reverse.
- **Who says so?** Company's own figure, independent estimate, or a news story repeating either?
- **What is included?** Chips only, the whole data centre, hardware manufacture?
- **How old is it?** Epoch AI's estimate of about 0.3 Wh for a typical ChatGPT query is about ten times lower than
  an older, widely quoted 3 Wh ([greenai.guide](https://greenai.guide/how-do-i/check-a-claim-about-ai-energy-use/)).
- **Compared with what?** "Ten times a web search" means little without the search figure and its date.
- **Efficiency or total?** Cheaper per use can still mean more in total.

Boundaries differ widely: Mistral AI's life-cycle assessment put a 400-token response at 1.14 g CO₂e and 45 mL of
water, which is not directly comparable with a chips-only figure
([greenai.guide](https://greenai.guide/how-do-i/check-a-claim-about-ai-energy-use/)). A short question and an image
or video differ by orders of magnitude. Uncertain is not the same as meaningless: look for a range.

## Greenwashing warning signs

- Vague labels with no numbers.
- Neutrality through offsets or annual renewable certificates rather than reduced emissions.
- Efficiency presented as reduction.
- No boundary, or a chips-only figure set against a full-boundary one.
- Cherry-picked comparisons against an old or unusually inefficient baseline.
- Self-reported figures with no published method and no independent check.
- A renewable-energy pledge taken to make every use of a service green.

## Reporting standard for public claims

Report enough that a sceptical reader could check it:

- Method: tool, version, measured or estimated.
- Boundary: included and excluded.
- Functional unit.
- Carbon basis: location-based, and market-based if used. SCI does not let offsets or certificates reduce a score.
- Totals and trends over time, not just the best single figure.
- Uncertainty: ranges, number of runs, assumptions.
- Offsets reported separately, never netted off silently.
- Independent review for important public claims.
