# Reporting templates

Contents

- Measurement method (one page, write once per workload)
- Figure record (one per reported number)
- Sustainability report section
- Research paper table
- Model card entry
- Short public statement

Fill in square brackets. Leave a field as "not measured" or "outside boundary" rather than deleting it: a visible
gap is honest, a missing one misleads. Every number must come from the user's own measurements or a cited source.

## Measurement method

```markdown
## How we measure the energy of [workload or feature]

- Question this answers: [decision the figure supports]
- Functional unit: [per successful task / per request / per document / per training run]
  Success means: [the check a task must pass]
- Boundary
  - In: [accelerator, rest of server, idle and reserved capacity, data-centre overhead (PUE), ...]
  - Out, and why: [network, users' devices, embodied emissions, training, human review, ...]
- Method: [measured / attributed / estimated]
  - Tools and versions: [e.g. CodeCarbon, EcoLogits, NVML, Kepler, with versions]
  - Sampling: [rate, whole-job integration]
  - Idle baseline: [measured how; included or reported separately]
  - Allocation rule for shared energy: [busy time / token weight / pro rata idle]
- Carbon: location-based intensity from [source], [hourly / annual], region [x]
  Market-based (corporate reporting only): [instrument and source, or "not used"]
- Water: WUE from [source] for [site or fleet average, period]; off-site water [in / out]
- Embodied: [source, lifetime assumed, allocation rule] or "outside boundary"
- Repeats: [number of runs]; report mean and range
- Quality measure: [accuracy, task-success rate]
- Owner and review date: [name, date]
```

## Figure record

```markdown
| Field | Value |
|---|---|
| Figure | [value] [unit] per [functional unit] (range [low] to [high]) |
| Total for the period | [value] [unit], [period] |
| Label | measured / attributed / estimated |
| Model and version | [x] |
| Hardware and region | [x] |
| Date and time window | [x] |
| Inputs | [prompt set or dataset], input and output tokens |
| Tool and version | [x] |
| Boundary | see method, [link] |
| Quality at the time | [x] |
| Assumptions (estimates only) | model size, hardware, utilisation, PUE, grid intensity, with low and high cases |
| Source if not ours | [supplier or publication], quoted as theirs |
```

## Sustainability report section

Report AI inside the existing greenhouse gas inventory, not as a separate figure
([greenai.guide](https://greenai.guide/how-do-i/report-ai-emissions-in-a-sustainability-report/)):

- **Scope 2:** electricity for AI hardware you run, on both location-based and market-based methods
  ([greenai.guide](https://greenai.guide/how-do-i/report-ai-emissions-in-a-sustainability-report/)).
- **Scope 3:** cloud and hosted AI services, commonly under Category 1 (purchased goods and services) of the
  standard's 15 categories. The standard does not single out cloud, so state your choice
  ([greenai.guide](https://greenai.guide/how-do-i/report-ai-emissions-in-a-sustainability-report/)).
- **Gaps:** estimate from tokens, calls or compute hours times a published or supplier energy figure and a grid
  intensity; write down every assumption; replace with supplier data as it arrives.
- **Intensity metric:** emissions or energy per request or per successful task, next to the total.
- **Common faults:** market-based only; embodied emissions dropped without saying so; a total with no intensity
  measure.

Whether reporting is mandatory depends on where the company is. In the EU, the Council of the EU reports the
Corporate Sustainability Reporting Directive was narrowed in 2026 to companies with more than 1,000 employees and
more than €450 million net turnover; smaller firms may still be asked by customers in scope
([greenai.guide](https://greenai.guide/how-do-i/report-ai-emissions-in-a-sustainability-report/)).

Paragraph to adapt (fill the scope names from the bullets above):

```markdown
AI workloads. Electricity for AI hardware we operate is included in [purchased-electricity scope] ([x] kWh;
[x] t CO₂e location-based, [x] t CO₂e market-based). Hosted AI and cloud services are
reported in [value-chain scope], purchased goods and services ([x] t CO₂e), using [supplier data /
our estimate from token counts with EcoLogits and grid source]. Energy per successful
[task] was [x] Wh (range [x] to [x]) against [x] Wh in [baseline period]; total AI
energy [rose / fell] by [x]. The boundary excludes [items]. Offsets are reported
separately and are not netted off. Method: [link].
```

## Research paper table

Report compute and energy as results, not as a footnote, covering all runs, not only the winning one
([greenai.guide](https://greenai.guide/how-do-i/report-energy-use-in-a-research-paper/)).

```markdown
| Item | Value |
|---|---|
| Hardware | [GPU model and count, CPU, memory] |
| Run time | [GPU-hours] final runs; [GPU-hours] tuning and failed runs |
| Energy | [kWh], measured / estimated with [tool, version] |
| Location | [country or grid region]; carbon intensity [gCO₂e/kWh], source [x] |
| Emissions | [kg CO₂e] |
| Inference | [energy] per thousand requests at batch size [x], sequence length [x] |
| Boundary | data-centre overhead (PUE) included / excluded |
| Uncertainty | [range and how derived] |
```

Also report results against compute (for example accuracy per kWh) next to the best score, include negative
efficiency results, and point to the GREENER principles for group-level practice.

## Model card entry

Fill the Hugging Face `co2_eq_emissions` field: emissions in grams, the source of the figure, training type
(pre-training or fine-tuning), location and hardware
([greenai.guide](https://greenai.guide/how-do-i/measure-carbon-footprint-of-training-a-model/)).

## Short public statement

Use only after the claims checklist passes (see [honest-claims.md](honest-claims.md)):

```markdown
[Feature] used [x] Wh per [successful task] in [month and year], [measured / estimated]
with [tool] on [hardware, region], down from [x] Wh in [baseline month] on the same
workload and quality bar. Total energy for the feature over the same period [rose /
fell] to [x] kWh. The figure covers [boundary] and excludes [items]. Method: [link].
```
