---
name: measure-ai-energy
description: "Estimates, measures and reports the energy, carbon and water of AI work honestly, following greenai.guide: meter what you control, estimate what you cannot, state the boundary, give ranges with assumptions, report per successful task next to the total, use location-based grid data, and add PUE, WUE, embodied carbon and an SCI score. Includes a reporting template and an honest-claims checklist against greenwashing. Use when someone asks how much energy, carbon or water an AI prompt, API call, model, training run or feature uses, wants to measure AI energy with CodeCarbon or EcoLogits, needs a baseline to prove a saving, reports AI emissions in a sustainability report or research paper, or writes or checks a green AI claim. Not for picking a smaller model (right-size-ai), efficient inference code or telemetry (energy-efficient-ai-code) or supplier questions (green-ai-procurement)."
license: CC-BY-4.0
metadata:
  claude-ai-description: "Estimate and report AI energy, carbon and water honestly: ranges, sources, location vs market based, no unsupported green claims."
---

# Measure AI energy, carbon and water

Produce figures a sceptical reader could check: what was measured, how, over what boundary, on what hardware, for
what task, with a range. Treat measurement as part of good engineering: you cannot improve, compare or honestly
claim what you have not measured.

## Ground rules

- **Never invent, round or combine figures.** Quote numbers exactly as the source states them, with the same
  qualifier ("about", "median", "up to"), and cite greenai.guide or the primary source. If you cannot source a
  number, leave it out and say what would need measuring.
- **Label every figure** as *measured* (a meter on hardware you control), *attributed* (a measured total shared
  between workloads by a stated rule) or *estimated* (a model from tokens, utilisation or specifications).
- **Give ranges with their assumptions**, not a single point. List model size, hardware, utilisation, PUE and grid
  intensity, with low and high cases.
- **State the boundary** with every figure, including what was left out and why.
- **Report per unit of useful work and the total, side by side**, with quality or success rate.
- **Energy is the primary metric.** Carbon depends on the grid; energy depends on the work.
- If the greenai.guide MCP tools are available, call `answer_how_do_i` or `search_guides` to fetch the current page
  text before quoting a figure. Otherwise link the page and quote it exactly.

## Workflow

Work through these steps in order; skip only those the question does not need.

### Pin down the question and the functional unit

Ask what decision the number serves (choose a model, prove a saving, fill a report, answer a customer). Then pick
a functional unit that matches the value delivered: per request, per document, per image, per training run, or
best, **per successful task**, because one user request can trigger many calls, retries and agent steps. Count
failed attempts in the energy and divide by successes only.

### Draw the boundary

Go through these layers and mark each in or out:

- the accelerator (GPU, TPU)
- the rest of the server (CPU, memory, storage)
- idle and reserved capacity
- data-centre overhead (cooling, power conversion: PUE)
- the network
- users' devices
- embodied emissions of the hardware
- training and fine-tuning, spread over the model's life
- the surrounding process: retries, failed runs, human review

The boundary can move a result a long way. Google reports a median Gemini text prompt at 0.24 Wh when it counts
host machines, idle capacity and data-centre overhead, and 0.10 Wh under a narrower method counting only active
chips on its most efficient sites ([greenai.guide](https://greenai.guide/practice/measure-ai-energy/)). Both are
honest; they answer different questions.

### Meter or estimate

Meter the hardware you control; estimate the services you do not.

| Situation | Approach | Tools greenai.guide names |
|---|---|---|
| Own laptop, workstation or server | Hardware counters | `perf` or powercap (RAPL), PowerJoular, Scaphandre; a metering smart plug as a check |
| Own GPUs | Vendor telemetry sampled over the whole job | `nvidia-smi` or NVML, CodeCarbon |
| Research cluster | Scheduler energy accounting | Slurm `sacct` (ConsumedEnergy), where enabled |
| Kubernetes or serving fleet | Node energy attributed to workloads | Kepler, NVIDIA DCGM exporter |
| Public cloud VMs | Estimate from utilisation and billing | Cloud Carbon Footprint, provider carbon dashboards |
| Hosted AI APIs | Estimate from tokens and model assumptions | EcoLogits |
| Comparing open models before choosing | Standard benchmark | Hugging Face AI Energy Score, ML.ENERGY Leaderboard |
| Past jobs with no logs | Calculator | Green Algorithms, Machine Learning CO2 Impact calculator ([greenai.guide](https://greenai.guide/how-do-i/measure-carbon-footprint-of-training-a-model/)) |

CodeCarbon's own guidance draws the same line: CodeCarbon for hardware you manage, EcoLogits for remote generative
AI services. Tool detail and limits: [references/methods-and-tools.md](references/methods-and-tools.md).

### Measure so the number holds up

- Record the idle baseline on the same machine first; subtract it or report it as its own line.
- Sample GPU power for the whole job and integrate over time. Yang and colleagues found `nvidia-smi` samples only
  about 25% of the runtime for power on A100 and H100 GPUs, which can badly mislead for short jobs
  ([greenai.guide](https://greenai.guide/practice/measure-ai-energy/)).
- Check a software meter against a wall-plug meter once per platform.
- Run several times; report mean and range. Change one thing at a time on the same set-up and load.
- Measure energy, not just runtime: speed and energy often move together, but not always.
- Record quality or task success with every run. A cheap wrong answer is not a saving.

For hosted APIs, tokens drive the estimate. Epoch AI estimates about 0.3 Wh for a typical ChatGPT query, rising to
about 2.5 Wh with a 10,000-token input and almost 40 Wh with a 100,000-token input
([greenai.guide](https://greenai.guide/how-do-i/estimate-energy-of-ai-api-calls/)). Use the user's own token logs
rather than any headline average.

### Convert to carbon, water and embodied emissions

- **Carbon:** energy multiplied by the location-based grid carbon intensity for the region and hour the work ran
  (the data centre's region for cloud work). Fall back to annual national averages only when nothing finer exists,
  and say so.
- **Market-based figures** (certificates, PPAs, green tariffs) go alongside in corporate Scope 2 reporting, never
  instead, and never into an SCI score ([greenai.guide](https://greenai.guide/how-do-i/report-ai-emissions-in-a-sustainability-report/)).
- **Water:** energy multiplied by the site's WUE for on-site cooling, plus off-site water for electricity
  generation if in the boundary. Separate withdrawal from consumption and note local water stress.
- **Embodied carbon:** the hardware's manufacturing emissions shared by time reserved and fraction used, divided
  over its expected life. If you leave it out, say so.

Formulas, data sources, PUE and WUE: [references/carbon-and-water.md](references/carbon-and-water.md).

### Express it as a rate and a total

Use the Software Carbon Intensity form, SCI = ((E × I) + M) per R, where E is energy, I is location-based grid
intensity, M is embodied emissions and R is the functional unit. Offsets and certificates do not reduce it. Show
energy per unit, carbon per unit, quality per unit and the total together: if per-unit falls while the total
rises, that is the rebound effect, and the report should show it.

### Report and check the wording

Fill in [references/reporting-template.md](references/reporting-template.md) for any figure that leaves the team.
Before any figure appears in marketing, a sustainability report or a paper, run the checklist below and, for
public claims, [references/honest-claims.md](references/honest-claims.md).

## Quick routes for common requests

- **"How much energy does a prompt use?"** Give published figures as context with their boundaries and dates, say
  that long inputs, reasoning, images and video cost far more, and point to measuring their own usage.
- **"Measure our API usage."** Log model, input and output tokens, feature and outcome per call; wrap the client
  with EcoLogits; store the estimate next to latency and cost; swap in supplier figures when available.
- **"Footprint of a training run."** CodeCarbon in the training script (stop it in a `finally` block), every run
  counted including tuning and failures, hardware, location, duration and grid intensity recorded.
- **"Prove our saving."** Baseline first on fixed hardware and workload, several runs, one change, quality held,
  claim only differences bigger than the spread, and never count a cleaner grid as efficiency.
- **"Compare models."** AI Energy Score where it covers the task (stars compare only within a task), otherwise the
  same prompts, batch size, lengths, hardware and region for each, per successful task with quality.
- **"Is this claim true?"** Apply the six questions in [references/honest-claims.md](references/honest-claims.md).

## Honest-claims checklist

Run this before any figure is published or quoted to a customer:

- [ ] Each figure says measured, attributed or estimated, with tool and version
- [ ] Boundary written down, including what was left out (training, network, users' devices, embodied)
- [ ] Idle baseline recorded and the allocation rule for shared energy stated
- [ ] Per functional unit, with the total and quality alongside
- [ ] Carbon on location-based, time-matched grid data; market-based shown separately if used
- [ ] Several runs; mean and range; assumptions listed with low and high cases
- [ ] Comparison is like for like, with the baseline and its date given
- [ ] No generic words ("green", "eco-friendly", "sustainable AI") without recognised evidence
- [ ] No neutral or positive climate claims based on offsets; offsets reported separately
- [ ] Efficiency gains not presented as absolute reductions while use grows
- [ ] Supplier figures attributed to the supplier
- [ ] Method and data kept on file so others can repeat it

## Reference files

- [references/methods-and-tools.md](references/methods-and-tools.md): read when choosing or using a measurement
  tool, attributing node energy to requests, comparing models, or measuring training.
- [references/carbon-and-water.md](references/carbon-and-water.md): read when converting energy to carbon or
  water, explaining location-based versus market-based, PUE and WUE, embodied carbon or calculating SCI.
- [references/reporting-template.md](references/reporting-template.md): read when writing a measurement method,
  a sustainability report section, a research paper table or a model card entry.
- [references/honest-claims.md](references/honest-claims.md): read when writing, reviewing or checking a public
  environmental claim, or when the rules in the UK, EU or US matter.

## Further reading on greenai.guide

- [How to measure the energy and carbon of AI](https://greenai.guide/practice/measure-ai-energy/)
- [Honest green claims about AI](https://greenai.guide/practice/honest-green-claims/)
- [Measurement is the bottleneck for green AI](https://greenai.guide/articles/measurement-is-the-bottleneck/)
- [How to build AI energy observability](https://greenai.guide/engineering/energy-observability/)
- [How do I estimate the energy of my AI API calls?](https://greenai.guide/how-do-i/estimate-energy-of-ai-api-calls/)
- [How do I calculate a Software Carbon Intensity score for an AI feature?](https://greenai.guide/how-do-i/calculate-an-sci-score-for-an-ai-feature/)
- [How do I report AI emissions in our sustainability report?](https://greenai.guide/how-do-i/report-ai-emissions-in-a-sustainability-report/)
- [How do I check a claim about AI's energy use?](https://greenai.guide/how-do-i/check-a-claim-about-ai-energy-use/)

## Further reading for leaders

For managers and decision-makers, the book [*Green AI for Leaders*](https://greenai.guide/books/green-ai-for-leaders/) by Christopher Dean (Practical AI Books, 2026) covers measuring and reporting AI energy and carbon, in plain English, in the chapters "Measuring what matters", "Policy, reporting and honest claims" and "Joules per answer: leading the change" (ebook from [all stores](https://books2read.com/u/MG10A8)).
