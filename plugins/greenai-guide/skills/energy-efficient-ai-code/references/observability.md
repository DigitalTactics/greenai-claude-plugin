# AI energy observability

From greenai.guide's [How to build AI energy observability](https://greenai.guide/engineering/energy-observability/)
and [How do I track AI energy per task rather than in total?](https://greenai.guide/how-do-i/track-ai-energy-per-task/).
Read this when instrumenting model calls, agents or serving nodes, or when a feature needs an energy budget.

## Contents

- What to record per call and per task
- Method labels and attribution
- OpenTelemetry GenAI conventions
- Prometheus, Kepler and GPU exporters
- Instrumentation sketch
- Energy budgets like SLOs
- Agents and distributed traces
- Privacy and retention

## What to record per call and per task

Low-cardinality metrics plus one trace span per model call; leave out the content.

| Field | Attribute name | Why |
|---|---|---|
| Operation, provider | `gen_ai.operation.name`, `gen_ai.provider.name` | Separates chat, embeddings, tools, retrieval |
| Model requested and served | `gen_ai.request.model`, `gen_ai.response.model` | Routers change it per call |
| Tokens in and out | `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens` | Energy rises with tokens |
| Cached and reasoning tokens | `gen_ai.usage.cache_read.input_tokens`, `gen_ai.usage.reasoning.output_tokens` | Cache reads avoid work; reasoning adds it |
| Output cap | `gen_ai.request.max_tokens` | Shows whether limits are set at all |
| Latency | `gen_ai.client.inference.duration` | Busy time is an attribution key |
| Outcome | `error.type`, your own task outcome | Failed calls cost energy and deliver nothing |
| Retries, response-cache hits | your own counters | Retries multiply cost; hits avoid calls |
| Agent and tool steps | `gen_ai.agent.name`, `gen_ai.tool.name` | Loops are the usual runaway |
| Hardware pool, region, time | your pool label, `cloud.region` | Explains energy per token; needed for carbon |
| Energy | your own metric in joules, with a method label | The thing to manage |

Keep request, user and conversation IDs on spans only, never as metric labels.

**Choose the functional unit deliberately.** Per successful task is usually best, because one user request can
involve many calls; per call hides retries and agent loops. Count all energy, including failed attempts, divided by
successful tasks. Report the total alongside: if energy per task halves while tasks triple, the total still rises
(rebound).

## Method labels and attribution

Every energy figure carries one label: *measured* (a meter on hardware you control), *attributed* (a measured node
total shared between requests by a stated rule) or *estimated* (a model from tokens, as for hosted APIs).

To attribute node energy to requests on self-hosted serving:

- Per device, per short window, take measured energy (RAPL, NVML energy counter, node reading).
- Subtract idle, measured on the same node with the model loaded and no traffic.
- Share active energy between requests by busy time or a token weight; if weighting by tokens, give output tokens a
  larger weight fitted from your own benchmarks (decoding costs more per token than prefill).
- Report idle energy as its own line per pool, or share it out and say so. Hiding it makes a half-empty GPU pool
  look efficient.
- Reconcile: attributed plus idle must equal the measured total. Alert when it does not.

For hosted APIs, estimate from tokens with coefficients fitted from your own measurements or a published method,
and label the result *estimated*. Never ship made-up coefficients: no entry means no estimate.

## OpenTelemetry GenAI conventions

Use them for everything they cover and add your own namespaced energy metric, because they define no energy metric.
They moved to their own repository and released v0.1.0 in November 2026; they are still at Development status, so
pin the version you implement and expect renames
([energy observability](https://greenai.guide/engineering/energy-observability/)). Points that matter in code:

- Totals come from the usage counters (`gen_ai.client.inference.usage.input_tokens` and `...output_tokens`,
  labelled by modality); the per-operation histograms show spread and should not be used for totals.
- Inference spans are named `{operation} {model}`; an agent run is an `invoke_agent {agent}` span and each tool run
  an `execute_tool {tool}` span. Model and tool calls per agent run are early warnings of loops.
- Prompt, response, system-instruction and tool-definition attributes are Opt-In and likely to contain personal
  data. Leave them off in production.
- For node and device telemetry you collect yourself, OpenTelemetry's hardware conventions define `hw.energy` (a
  counter in joules) and `hw.power` (a gauge in watts); prefer `hw.energy`.

## Prometheus, Kepler and GPU exporters

- **Export joules as a counter**, not watts as a gauge; `rate(joules[5m])` gives watts and counters survive scrape
  gaps. Check the stored name (OpenTelemetry's Prometheus rules may add `_joules` and `_total` suffixes).
- **Mind cardinality:** every label combination is a new series; no user IDs or other unbounded values.
- **Kepler** (Kubernetes) exports node, pod and container energy by splitting measured active power in proportion to
  CPU time; zones overlap, so filter on one; GPU support is experimental. It suits trends and relative comparisons
  more than absolute power budgets.
- **GPU exporters** (such as NVIDIA's DCGM exporter) publish an energy counter; check metric names for the version
  you deploy.
- **Serving metrics** (for example llama.cpp's `--metrics` token counters) let you check measured node energy
  against server-side tokens.

## Instrumentation sketch

Wrap each model call in a span, record token counters and duration, and add an energy counter only when you have
coefficients you fitted yourself. Names under `example.*` stand for your own namespace.

```python
def chat(client, model, messages, *, provider, pool, region, feature, max_tokens):
    base = {"gen_ai.operation.name": "chat", "gen_ai.provider.name": provider,
            "gen_ai.request.model": model}
    labels = {**base, "example.pool": pool, "cloud.region": region, "example.feature": feature}
    with tracer.start_as_current_span(f"chat {model}", kind=SpanKind.CLIENT,
                                      attributes={**base, "gen_ai.request.max_tokens": max_tokens}) as span:
        start = time.monotonic()
        response = client.chat.completions.create(model=model, messages=messages, max_tokens=max_tokens)
        usage = response.usage
        span.set_attributes({"gen_ai.response.model": response.model,
                             "gen_ai.usage.input_tokens": usage.prompt_tokens,
                             "gen_ai.usage.output_tokens": usage.completion_tokens})
        duration.record(time.monotonic() - start, labels)
        input_usage.add(usage.prompt_tokens, {**labels, "gen_ai.token.modality": "text"})
        output_usage.add(usage.completion_tokens, {**labels, "gen_ai.token.modality": "text"})
        joules = estimate_joules(model, pool, usage.prompt_tokens, usage.completion_tokens)
        if joules is not None:                       # None when no fitted coefficients exist
            energy.add(joules, {**labels, "example.energy.method": "estimated"})
        return response

with task("ticket-tagger", feature="support-tagging") as t:   # one span and outcome per user task
    reply = chat(client, "small-model", messages, provider="...", pool="cpu-pool-a",
                 region="...", feature="support-tagging", max_tokens=OUTPUT_CAP)
    if passes_schema_check(reply):
        t["outcome"] = "success"
```

Record errors too: set the span status and `error.type`, record duration, and re-raise. The `task` context manager
increments a task counter labelled with the outcome, defaulting to failure.

Energy per successful task over a day, in PromQL:

```promql
sum(increase(example_inference_energy_joules_total[1d]))
  / sum(increase(example_task_completed_total{example_outcome="success"}[1d]))
```

## Energy budgets like SLOs

- **Indicator:** energy per successful task per feature over a rolling window; tokens per successful task where
  energy is not available (it moves first).
- **Budget:** from a measured baseline, tightened when a change earns headroom.
- **Alerts:** sustained rise over baseline; jumps in model or tool calls per agent run; idle share in a GPU pool;
  reconciliation failures.
- **Gate changes** in CI with token or energy budgets (see [ci-energy-tests.md](ci-energy-tests.md)).
- **Watch the total** on the same dashboard to see rebound.

## Agents and distributed traces

One trace per user-facing task, propagated across services, queues and background jobs (W3C Trace Context). One
`invoke_agent` span per task or sub-agent, an inference span per model call, an `execute_tool` span per tool call,
spans for retrieval and embeddings. Roll totals up from metrics recorded on every call, not from sampled traces.
Count retries and cache hits explicitly ([energy observability](https://greenai.guide/engineering/energy-observability/)).

## Carbon

Multiply energy by grid carbon intensity for the region and hour at query time, keeping energy as the primary
figure; carbon depends on the grid, energy on your code. Store intensity as a gauge per region and join on
`cloud.region`. For reporting figures, hand over to the measure-ai-energy skill.

## Privacy and retention

Log counts, not content. Keep content capture off by default; if needed for debugging, store it separately under
access control with a short expiry and reference it by URI. Hash or drop user identifiers in spans unless needed.
Keep aggregate metrics for months, traces for days or weeks. Telemetry has a footprint too: sample traces and drop
labels nobody queries.
