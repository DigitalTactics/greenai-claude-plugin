# CPU versus GPU inference: deciding by measurement

From greenai.guide's [How to benchmark CPU versus GPU inference for energy](https://greenai.guide/engineering/cpu-vs-gpu-inference/).
Read this when someone asks whether to serve a model on CPUs or GPUs, or wants to compare hardware or runtimes for
energy. Neither is greener by default: decide on energy per successful request at the traffic levels the service
actually sees.

## Contents

- When a CPU can win, when a GPU wins
- A fair comparison
- Running the load
- Measuring energy (RAPL, NVML, whole node)
- What to calculate
- The break-even rate
- What to report

## When a CPU can win, when a GPU wins

**A CPU can use less energy per request** when the model is small or quantised, requests arrive one at a time or
rarely, and the CPU server is already running for other reasons. Batch size one under-uses an accelerator (decoding
is memory-bound), and a GPU server's idle draw is charged to the few requests it serves. Quantisation helps CPUs
too, on processors with the right integer instructions; on old hardware without them a quantised model can run
more slowly.

**A GPU usually wins** once there is enough concurrent traffic to batch requests, and for models too large or slow
for a CPU within the latency target. Fernandez and colleagues found that applying suitable inference optimisations
could cut total energy by up to 73% from unoptimised baselines, with gains depending heavily on workload shape,
software stack and hardware; they also found FLOP-based estimates significantly underestimate real energy
([CPU vs GPU inference](https://greenai.guide/engineering/cpu-vs-gpu-inference/)). So benchmark the GPU with the
serving features you would actually use, and measure rather than calculate.

None of this proves a CPU will win for a given service; it tells you when the test is worth running.

## A fair comparison

Hold everything constant except the hardware, and compare at matched quality and latency.

- Fix the model and version; record precision or quantisation on each platform. A low-bit CPU build against a
  half-precision GPU build is two models: say so and check quality on both.
- Fix the prompts: a few hundred real, anonymised requests with their natural spread of input lengths, under
  version control.
- Fix generation settings: max output tokens, temperature zero, stop sequences, seed.
- Check quality on every response (expected label, regular expression, schema). Count only passing answers. A
  fast wrong answer is not a saving.
- Use the same serving interface on both sides (an OpenAI-compatible endpoint, for example llama.cpp's server or
  vLLM), so the client is identical.
- Set a latency target (for example a high-percentile response time) and discard configurations that miss it.

## Running the load

- **Idle with the model loaded**, measured for a few minutes. This decides the break-even.
- **Warm-up** before measuring, so caches, compiled kernels and clocks settle.
- **Steady load levels** from the quietest hour to the busiest, with random (Poisson) arrivals; discard a ramp at
  the start of each level and measure a window of several minutes.
- **Batch settings:** record the server's maximum batch or slot settings and try two or three; for offline jobs,
  test fixed batch sizes directly.
- **Repeat** each level at least three times; report mean and range.
- **Find the ceiling:** raise the rate until latency breaks the target or achieved throughput stops tracking the
  offered rate.
- Run the load generator on another host so its CPU use does not land in the CPU node's figures.

## Measuring energy

Read cumulative counters at the start and end of each window; use sampled power only where no counter exists.
Check software meters against a whole-node reading once per platform.

- **CPU package and DRAM: RAPL** via Linux powercap (`/sys/class/powercap/`, `energy_uj` in microjoules). Sum the
  `package-N` zones plus `dram` where it exists; do not add `core`, `uncore` or `psys` on top (they overlap). Handle
  counter wrap at `max_energy_range_uj`. Readings usually need root. Virtual machines usually expose no RAPL zones,
  so on cloud VMs you will probably have to estimate.
- **GPU: NVML.** Prefer `nvmlDeviceGetTotalEnergyConsumption` (millijoules since driver reload, Volta or newer).
  Sampled power (`nvmlDeviceGetPowerUsage`) is a fallback: Yang and colleagues found that on A100 and H100 GPUs
  `nvidia-smi` sampled only about 25% of the runtime for power
  ([CPU vs GPU inference](https://greenai.guide/engineering/cpu-vs-gpu-inference/)). NVML utilisation is the share
  of time any kernel ran, not how full the compute units were.
- **Whole node:** a metering power strip or analyser at the wall, or the BMC (`ipmitool dcmi power reading`),
  sampled every few seconds over long windows. Cooling and other data-centre overhead sit outside even this; apply
  PUE separately if it is in your boundary.

```python
def rapl_joules(before, after, max_range_uj):
    """Package energy between two readings of energy_uj, allowing for one wrap."""
    delta = after - before
    if delta < 0:                 # counter wrapped at max_energy_range_uj
        delta += max_range_uj
    return delta / MICROJOULES_PER_JOULE
```

## What to calculate

At each load level:

| Metric | How |
|---|---|
| Energy per successful request (J) | Window energy divided by requests that completed and passed the quality check. The decision metric. |
| Energy per output token (J) | Window energy divided by output tokens. Cross-check only: a platform with longer answers looks cheaper per token and dearer per request. |
| Idle power (W) | Idle-window energy divided by its duration |
| Dynamic energy per request (J) | (Window energy minus idle power times duration) divided by successes |
| Utilisation, latency (median and a high percentile), cost per successful request | Context; utilisation is not a substitute for energy |

## The break-even rate

At a steady rate λ below capacity, energy per request is roughly P_idle ÷ λ + e(λ), where e(λ) is the extra energy
per request at that rate. The GPU uses less energy per request when:

> λ > (P_idle,GPU minus P_idle,CPU) ÷ (e_CPU minus e_GPU)

Plot measured curves and read the crossing rather than plugging in one number: e(λ) falls on a GPU as batches fill,
CPU capacity comes in steps (a second node doubles idle power), and a GPU that scales to zero only pays idle for
the hours it runs. Compare like with like (whole node against whole node) and only at points inside the latency
target.

- Break-even above the busiest hour: the CPU is the lower-energy choice for this workload.
- Break-even below the quietest hour: the GPU is.
- In between: route quiet-hour traffic to CPUs, share the GPU across services, or scale it to zero when idle.

## What to report

Enough for someone else to repeat the run: model, version, licence and precision per platform; prompt file hash,
count and input-length spread; generation settings; quality method and pass rate per platform; CPU and GPU node
specs, driver and runtime versions, launch flags and batch or slot settings; load levels, ramp, window and repeats;
meters and boundary (CPU package plus DRAM plus GPU, or whole node at the wall; PUE applied or not); per-level
results; mean and range across repeats and whether software meters were checked against the wall. Say whether
embodied carbon of new hardware is in or out of scope.

The greenai.guide page includes a full illustrative benchmark script (RAPL, NVML and BMC meters, Poisson load,
per-level JSON output) to adapt.
