# Energy tests in CI

From greenai.guide's [How to add energy-efficiency testing to CI/CD](https://greenai.guide/engineering/ci-energy-testing/).
Read this when adding token budgets, energy budgets or regression gates to a pipeline, or reviewing one. A CI energy
test answers a narrow question: did this change make a fixed workload use more or less than the code it replaces?
It does not give a production footprint.

## Contents

- What to measure
- Where to run it
- Dealing with noise
- Budgets and gates
- A sketch: benchmark, budget file, comparison
- Workflow and security
- What CI cannot tell you

## What to measure

Stable, cheap signals first:

| Signal | Tells you | Works on | Stability |
|---|---|---|---|
| Tokens in and out, model calls per task | Work asked of the model | Any runner | Deterministic for a fixed prompt |
| CPU time (user plus system, children) | Compute used by your process | Any runner | Good on a quiet machine |
| Wall time | End-to-end latency | Any runner | Noisy on shared machines |
| CPU package energy (RAPL) | Joules used by the processor package | Bare-metal Linux you control | Good, but whole-socket |
| GPU energy (NVML energy counter) | Joules used by the GPU board | NVIDIA GPUs you control | Good on long runs |

- **Tokens per task are the primary signal for AI features.** Input tokens are deterministic, so a change in count
  is a change in your code. Output tokens and call counts vary when the model samples: measure them on a fixed
  evaluation set and compare medians. Count calls as well as tokens, because loops and retries hide in totals.
- **Counting endpoints keep it cheap.** Calling a live model on every pull request costs energy and money: keep the
  set small, or count input tokens with the provider's counting endpoint and run full calls on a schedule.
- **CPU time is not energy.** It misses GPU work, memory, I/O and clock changes. Never report it as energy.
- **Tools:** CodeCarbon reads RAPL and NVML and estimates RAM; it samples on an interval, so it suits benchmarks
  lasting minutes. Scaphandre attributes RAPL power to processes but does not work on public cloud instances. Eco CI
  estimates energy from CPU utilisation on hosted runners; call its output an estimate.

## Where to run it

Token and CPU-time checks run anywhere. Gating hardware-energy tests need a dedicated runner you control: hosted CI
runners are virtual machines, and hardware counters are generally not exposed inside cloud VMs.

A good energy runner is bare metal (RAPL readable; NVML-capable GPU if GPU work is tested), quiet (one job at a
time, background services off), stable (fixed CPU frequency governor, turbo off where possible, recorded with
results) and unchanged between compared runs (same kernel, drivers, firmware; re-baseline after upgrades). Do not
loosen RAPL permissions on shared or multi-tenant machines.

## Dealing with noise

- Warm up before measuring.
- Repeat each side many times for short benchmarks and compare medians.
- Compare against the base branch in the same job on the same machine, not against a number recorded weeks ago.
- Interleave base and head (ABBA order) so drift affects both sides equally.
- Use a test that does not assume normal data, such as Mann-Whitney U.
- Gate on effect size and significance together: a change beyond a tolerance band and a small p-value.
- Track main-branch results over time to catch slow drift within tolerance.

## Budgets and gates

- **Absolute budgets** for things you can cap: a maximum token count and call count per representative AI task, set
  with headroom above today's median. A breach fails the build.
- **Relative tolerances** for things you can only compare (energy, CPU time): warn above a small increase, fail above
  a larger one only when the statistical test agrees. Set the bands from the spread you measure when nothing has
  changed; the page's example percentages are starting points, not standards.
- **Hard to bypass quietly:** read thresholds and the gate script from the target branch, so a pull request cannot
  loosen its own budget. Raising a budget is a separate reviewed change with a reason.
- **Allow deliberate trade-offs:** a reviewer can override with a recorded reason.
- **Credit improvements** and lower budgets to keep the gains.
- **Report** a short table (base median, head median, change, p-value, decision per metric) in the job summary and a
  single pull-request comment updated on each push. Say which figures are measured and which are proxies.

## A sketch

A benchmark command runs one representative task and prints its token usage as a JSON last line (names are
placeholders for your code):

```python
# bench/summarise_ticket.py
import json
from myapp.support import summarise_ticket

with open("bench/fixtures/ticket.txt") as f:
    result = summarise_ticket(f.read())
usage = result.usage                      # as reported by your model client
print(json.dumps({"tokens": usage.input_tokens + usage.output_tokens,
                  "calls": result.model_calls}))
```

A budget file lives on the target branch:

```json
{
  "repeats": "REPEATS",
  "warn_pct": "WARN_PCT",
  "fail_pct": "FAIL_PCT",
  "alpha": "ALPHA",
  "benchmarks": {
    "summarise-ticket": {"cmd": ["python", "-m", "bench.summarise_ticket"], "max_tokens": "TOKEN_BUDGET"}
  }
}
```

(Replace the placeholder strings with numbers tuned to your runner's measured noise.)

The comparison at the heart of the gate script:

```python
from statistics import median
from scipy.stats import mannwhitneyu

def compare(base, head, warn_pct, fail_pct, alpha, budget=None):
    base_median, head_median = median(base), median(head)
    ratio = head_median / base_median if base_median else float("inf")
    p_value = mannwhitneyu(head, base, alternative="greater").pvalue   # is head larger?
    if budget is not None and head_median > budget:
        return "fail"
    if ratio > 1 + fail_pct / 100 and p_value < alpha:
        return "fail"
    if ratio > 1 + warn_pct / 100:
        return "warn"
    return "ok"
```

Run base and head interleaved in the same job, collect tokens, calls, CPU time (`resource.getrusage(RUSAGE_CHILDREN)`
deltas), wall time and, where readable, RAPL package energy and the NVML energy counter, then compare each metric.
Handle RAPL counter wrap. The greenai.guide page has a complete illustrative gate script and GitHub Actions workflow.

## Workflow and security

- Self-hosted runners should almost never run untrusted code: skip pull requests from forks
  (`if: github.event.pull_request.head.repo.full_name == github.repository`), prefer ephemeral runners, or on public
  projects run energy tests after merge or on a schedule.
- Check out base and head into separate paths; run the gate script and budget from the base checkout.
- Install gate-script dependencies into a fresh virtual environment per job.
- Post the report even when the gate fails.

## What CI cannot tell you

CI measures a fixed workload on test hardware. It does not see the production request mix, cache hit rates,
serving utilisation and idle capacity, the provider's energy for hosted models (any watt-hour figure is an
estimate), grid carbon intensity, embodied carbon, or rebound in use. Treat CI numbers as regression signals, not
figures for a report, and measure production too (see [observability.md](observability.md)). Energy tests use
energy themselves: a handful of tasks per pull request, a fuller suite on a schedule.

Before asking an AI assistant to optimise code for energy, check the change can pay back: the energy saved per
execution times executions over the code's life must exceed the energy of the AI work, the engineer's machine and the
verification runs ([energy payback](https://greenai.guide/engineering/energy-payback/)). Hot paths usually pay back;
rarely run code usually does not.
