# Methods and tools

Contents

- Metering versus estimating
- Tools greenai.guide names, and how it describes them
- Measuring on your own computer or GPU
- Measuring a training run
- Estimating hosted API calls
- From node power to a single request
- Energy per successful task and baselines
- Comparing models
- What to record with every figure

Name only these tools unless the user brings another. Describe each the way greenai.guide does: most are
estimators, not meters, and should be labelled as such.

## Metering versus estimating

Metering reads actual power from hardware while the work runs; estimating calculates it from assumed power
ratings, run time and utilisation. Metering is accurate for what it covers but needs access to the hardware.
Estimates are useful when measurement is impossible, but can be far out, especially on shared cloud hardware.
The International Telecommunication Union's 2025 report named heavy reliance on indirect estimates as a pressing
problem ([greenai.guide](https://greenai.guide/articles/measurement-is-the-bottleneck/)).

Avoid simple rules of thumb such as kilowatt-hours per gigabyte for network traffic: Mytton, Lundén and Malmodin
showed in 2024 that network energy is mostly a fixed baseline
([greenai.guide](https://greenai.guide/articles/measurement-is-the-bottleneck/)).

## Tools greenai.guide names

| Tool | What it is, as the site describes it | Label results as |
|---|---|---|
| Metering smart plug | Whole machine at the wall; checks other tools | Measured |
| `perf`, powercap, Scaphandre, PowerJoular | Read processor counters (RAPL on many Intel and AMD chips) for CPU and memory energy on Linux | Measured |
| `nvidia-smi`, NVML | GPU power telemetry, sampled rather than continuous | Measured (sampled) |
| CodeCarbon | Open-source Python package; estimates processor, GPU and memory power and applies regional grid intensity | Estimated |
| Slurm `sacct` | ConsumedEnergy field in cluster accounting, where enabled | Measured by the cluster |
| Kepler | CNCF Sandbox project exporting node, pod and container energy to Prometheus; splits measured active power by CPU time; NVIDIA GPU support experimental | Attributed |
| NVIDIA DCGM exporter | GPU energy and power counters for Prometheus | Measured |
| Cloud Carbon Footprint, provider dashboards | Cloud estimates from utilisation and billing | Estimated |
| EcoLogits | Wraps the client libraries of common AI providers and returns estimated energy and global-warming impact per request from model and token counts | Estimated |
| Hugging Face AI Energy Score | Standard benchmark of measured GPU energy per task, with star ratings | Measured in a test set-up |
| ML.ENERGY Leaderboard | Open benchmark of inference energy for open models on known hardware | Measured in a test set-up |
| Green Algorithms, Machine Learning CO2 Impact calculator | Calculators from hardware, run time, memory or provider and location, for jobs you did not log ([greenai.guide](https://greenai.guide/how-do-i/measure-carbon-footprint-of-training-a-model/)) | Estimated |

The CO2 calculator and Green Algorithms are described on
[greenai.guide](https://greenai.guide/how-do-i/measure-carbon-footprint-of-training-a-model/); the full tool table
is on [greenai.guide](https://greenai.guide/practice/measure-ai-energy/).

## Measuring on your own computer or GPU

- Measure idle power first, with any model loaded but no work.
- Run the task with CodeCarbon, a counter-based tool or a smart plug recording throughout.
- Log GPU readings for the whole job and add them up over time; run long enough to cover many sampling intervals.
- Repeat several times; report mean and range.
- Check the software meter against a wall-plug meter once per machine.

GPU telemetry samples rather than watches: on A100 and H100 GPUs `nvidia-smi` samples only about 25% of the
runtime for power ([greenai.guide](https://greenai.guide/how-do-i/measure-energy-of-ai-on-my-own-computer/)).

## Measuring a training run

Lacoste and colleagues identified the main factors in 2019: server location and its grid, length of training, and
the make and model of hardware ([greenai.guide](https://greenai.guide/how-do-i/measure-carbon-footprint-of-training-a-model/)).

- Add an emissions tracker such as CodeCarbon and stop it in a `finally` block so it always closes.
- Name each run by project or experiment so configurations can be compared on energy and accuracy.
- Count tuning, failed and abandoned runs: the search is often most of the total.
- On clusters whose nodes have no internet access, follow CodeCarbon's offline guidance.
- Publish in the model card's `co2_eq_emissions` field (emissions in grams, source, training type, location,
  hardware) ([greenai.guide](https://greenai.guide/how-do-i/measure-carbon-footprint-of-training-a-model/)).

## Estimating hosted API calls

- Log model and version, input and output tokens, the feature that made the call and whether it succeeded.
- Wrap the client with EcoLogits; record the tool version.
- Store the estimate next to latency and cost; review the heaviest features at each release.
- Closed models' sizes and hardware are often assumed, so give a range and say so.
- Ask the supplier for measured figures and swap them in when available.

## From node power to a single request

There is no per-request power meter. Measure a node or device over a short window, then share it out by a stated
rule ([greenai.guide](https://greenai.guide/engineering/energy-observability/)), in this order:

- Take measured energy per device per window (RAPL, the NVML energy counter or a node reading).
- Subtract idle, measured on the same node with the model loaded and no traffic.
- Share active energy between requests by busy time, or by tokens with output tokens weighted more heavily
   (decoding cost more energy per token than prefill in Fernandez and colleagues' study), fitted from your own runs.
- Report idle as its own line per pool, or share it pro rata and say so. Hiding it makes a half-empty GPU pool
   look efficient.
- Reconcile: attributed parts plus idle must equal the measured total.

Kepler's own guide says its method suits trends and relative comparisons, and advises caution with absolute power
budgeting from its figures alone. Export energy as a counter of joules, keep it as the primary metric, and join
grid intensity at query time. The OpenTelemetry GenAI conventions (v0.1.0, Development status) cover tokens but
define no energy metric, so use your own namespaced one, and log counts, never prompt text
([greenai.guide](https://greenai.guide/engineering/energy-observability/)). Wiring this into code belongs to the
energy-efficient-ai-code skill.

## Energy per successful task and baselines

- Per call hides retries and agent loops; per request does not show usefulness; per successful task is usually
  best. Anthropic reported its agents typically used about four times more tokens than chat, and multi-agent
  systems about fifteen times more ([greenai.guide](https://greenai.guide/how-do-i/track-ai-energy-per-task/)).
- Energy per successful task means all energy, including failures and retries, divided by tasks that passed their
  check. Where only tokens exist, use tokens per successful task.
- A baseline needs the same hardware, region, software, settings, inputs and volume before and after, several runs,
  one change at a time, and quality recorded. Claim only differences bigger than the spread, and never count a
  cleaner grid as efficiency ([greenai.guide](https://greenai.guide/how-do-i/set-a-baseline-for-ai-energy-savings/)).

## Comparing models

- Start with Hugging Face's AI Energy Score where it covers the task: measured GPU energy per 1,000 queries for ten
  common tasks, one to five stars relative to other models on the same task
  ([greenai.guide](https://greenai.guide/how-do-i/read-an-ai-energy-score-rating/)).
- Stars compare only within a task. Read the energy number, not just the stars, and check whether reasoning was
  on: the 2025 refresh found reasoning models used, on average, 30 times more energy, and three models tested both
  ways used between 150 and 700 times more with reasoning on
  ([greenai.guide](https://greenai.guide/how-do-i/read-an-ai-energy-score-rating/)).
- Most closed commercial models are not rated, and the score covers GPU energy in a test set-up, not cooling, idle
  capacity or water.
- Otherwise measure each candidate on the same prompts, batch size, input and output lengths, hardware and region;
  compare per successful task with quality; never mix metered and estimated figures in one table without saying so.

## What to record with every figure

- What: model and version, task, dataset or prompt set, input and output tokens.
- Where and when: hardware, region, date and time.
- How: tool and version, sampling rate, measured, attributed or estimated, idle included or excluded.
- Boundary: which layers are in.
- Allocation rule for shared or idle energy.
- Spread: number of runs, mean and range.
- Quality: accuracy or task-success rate at the time.
