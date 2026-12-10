# Green AI design patterns: catalogue summary

Summary of the eighteen patterns in greenai.guide's
[catalogue of green AI design patterns](https://greenai.guide/engineering/design-patterns/). Use it when designing
or refactoring an AI feature, or when a review finding needs a named fix. Sketches are illustrations to adapt, not
tested library code. Every pattern is measured per successful task, including retries, escalations and cache
mistakes.

## Contents

- Avoid the call: deterministic first, run on intent, exact cache, semantic cache, generate once reuse many
- Pick the model: router, model cascade, reasoning on demand, right-size and quantise
- Shrink the call: prompt (prefix) cache, retrieval before generation, structured bounded output
- Bound the process: bounded agent loop, plan then execute
- Cheaper compute: batch window, early exit and speculative decoding
- Better time and place: carbon-aware scheduling, edge offload
- How they combine
- What goes wrong

## Avoid the call

Avoided calls are the largest and safest saving.

**Deterministic first.** Put code, lookups, regular expressions and classical algorithms in front of the model;
call it only when they all decline. Measure: share of requests answered without a model call, and their error
rate. Deterministic answers are also easier to test and audit.

```python
def answer(request):
    for handler in (parse_tracking_number, lookup_faq, convert_units):
        result = handler(request)          # each returns None if it doesn't apply
        if result is not None:
            return result
    return call_model(request)
```

**Run on intent, not on event.** Trigger generation when a user asks, debounce interactive triggers, generate shared
content once rather than per viewer. Measure: calls per active user, share of generated results opened or used.

**Exact response cache.** Key on a hash of the normalised request plus everything that changes the answer (model,
prompt version, retrieved document versions, permissions); expiry matched to how fast answers go stale. Personal
data in the cache needs the same protection as the source. Measure: hit rate, stale-answer complaints.

```python
key = sha256(f"{model}|{prompt_version}|{doc_versions}|{normalise(request)}".encode()).hexdigest()
if (hit := cache.get(key)) is not None:
    return hit
answer = call_model(request)
cache.set(key, answer, ttl=CACHE_TTL)
return answer
```

**Semantic cache.** Embed each request and reuse the answer of a stored request above a similarity threshold. A false
hit returns the right answer to the wrong question; tune the threshold on a labelled sample. Regmi and Pun reported
their semantic cache cut API calls by up to 68.8% across query categories; your traffic will differ
([design patterns](https://greenai.guide/engineering/design-patterns/)). Measure: hit rate and false-hit rate.

**Generate once, reuse many.** Keep a library of vetted outputs (components, clauses, descriptions) with tests and an
owner; search it before generating. Measure: share served from the library, defects traced to reused items.

## Pick the model

Use the smallest model that passes the quality bar for that request, decided per request.

**Router.** Rules or a small classifier predict difficulty and pick a tier. The router itself must be cheap. Hybrid
LLM reported up to 40% fewer calls to the large model with no drop in response quality; that is a cost result, not
an energy one ([design patterns](https://greenai.guide/engineering/design-patterns/)). Measure: quality per tier,
routing accuracy, energy per successful task.

**Model cascade.** Try the small model, check with a cheap gate (schema, tests, confidence), escalate only on
failure. Escalated requests pay twice; a tier that is too small can cost more than going straight to the large model.
FrugalGPT reported matching GPT-4's performance with up to 98% lower cost, on its benchmark datasets at 2023 prices;
cost, not energy ([design patterns](https://greenai.guide/engineering/design-patterns/)). Measure: escalation rate,
total tokens per successful task across all attempts.

```python
for tier in tiers:                     # ordered small to large
    if budget.exhausted():
        return Failure("budget")
    draft = tier.complete(request, max_output_tokens=tier.cap)
    budget.charge(draft)
    if all(gate(draft) for gate in gates):
        return draft
return Failure("no tier passed")
```

**Reasoning on demand.** Make thinking modes a per-request choice, switched on by the router or a failed first
attempt. Hugging Face's AI Energy Score team found the same model used between 150 and 700 times more energy with
reasoning enabled, measuring GPU energy on the leaderboard's tasks
([design patterns](https://greenai.guide/engineering/design-patterns/)). Measure: share of requests with reasoning
on, quality with and without.

**Right-size and quantise.** Pick the smallest model that passes, then test a quantised version. A smaller or
lower-precision model is not always faster or leaner on every workload, so measure energy per request on the same
hardware and load before and after. See [references/serving.md](serving.md).

## Shrink the call

**Prompt (prefix) cache.** Stable content first (system prompt, tool definitions, documents), changing part last.
A timestamp or user name near the top breaks every hit. Anthropic prices cache reads at 0.1 times the base input
price (less for some models), with a default lifetime of five minutes
([design patterns](https://greenai.guide/engineering/design-patterns/)). Measure: cached input tokens as a share of
all input tokens, from the provider's usage fields.

**Retrieval before generation.** Retrieve a few short, relevant passages instead of whole documents, codebases or
histories; summarise or drop old turns. Use an approximate nearest-neighbour index, rerank and filter by metadata,
re-embed only changed content, and test a small embedding model against a large one
([make vector search and RAG more efficient](https://greenai.guide/how-do-i/make-vector-search-and-rag-more-efficient/)).
Measure: input tokens per call, retrieval recall on a labelled set, answer quality.

**Structured, bounded output.** Ask for JSON against a schema, set a maximum output length, validate in code. A cap
too tight truncates and forces retries. Measure: output tokens per call, schema-failure and truncation rates.

```python
reply = model.complete(prompt, max_output_tokens=OUTPUT_CAP, response_format=INVOICE_SCHEMA)
invoice = Invoice.model_validate_json(reply.text)   # fail fast, don't re-ask in prose
```

## Bound the process

**Bounded agent loop.** Always, for any agent in production: a testable stop condition, limits on steps, tokens,
time and spend, loop detection on repeated actions, and a clean stop that reports what was done. Tune limits on real
traces. Measure: steps and tokens per completed task, share of runs ended by a limit.

```python
seen = set()
for _ in range(MAX_STEPS):
    action = agent.next_action(state)
    if action.is_done or goal_met(state):
        return state.result
    fingerprint = (action.tool, action.args_hash)
    if fingerprint in seen:
        return stop(state, reason="repeated action")
    seen.add(fingerprint)
    state = execute(action, state, budget)   # raises BudgetExceeded, never retries silently
return stop(state, reason="step limit")
```

**Plan, then execute with reusable functions.** A model writes a plan once as calls to named, tested functions;
plain code runs it; the model is called again only to fill gaps or write the final answer. Validate plans before
running them. Measure: model calls and tokens per task, plan-validation failures.

## Cheaper compute

Mainly for self-hosted serving: keep accelerators busy and skip work that does not change the answer.

**Batch window.** Queue deferrable work (archive tagging, nightly summaries, evaluations, embeddings) and send it in
batches. OpenAI's Batch API gives a 50% cost discount with a 24-hour completion window; self-hosted, vLLM improved
throughput 2 to 4 times at the same latency compared with earlier serving systems
([design patterns](https://greenai.guide/engineering/design-patterns/)). Measure: requests per GPU-hour or energy per
item, before and after.

**Early exit and speculative decoding.** Adaptive computation when you control the serving stack. Speed-ups are not
energy savings; measure energy per request directly. See [references/serving.md](serving.md).

## Better time and place

These change emissions more than energy; add them on top of the others.

**Carbon-aware scheduling.** Schedule training, fine-tuning, evaluation and batch inference against a
carbon-intensity forecast; choose low-carbon regions where latency and data rules allow. The deadline wins over the
forecast.

```python
window = min(forecast(region, hours=FORECAST_HOURS), key=lambda slot: slot.g_co2_per_kwh)
if window.start - now() <= job.max_delay:
    queue.submit(job, not_before=window.start)
else:
    queue.submit(job)                      # the deadline wins over the forecast
```

**Edge offload.** Run a small or quantised model on the device or a nearby server and send only hard cases to the
cloud. Watch battery, fleet updates, and the embodied carbon of buying new devices for AI.

## How they combine

In layers, cheapest checks first:

| Layer | Patterns | Number to watch |
|---|---|---|
| Avoid the call | deterministic first, run on intent, exact and semantic cache, reuse | Share of tasks with no model call |
| Pick the model | router, cascade, reasoning on demand, right-size | Escalation rate; quality per tier |
| Shrink the call | prefix cache, retrieval, bounded output | Input and output tokens per call |
| Bound the process | bounded loop, plan then execute | Calls and tokens per completed task |
| Cheaper compute | batch window, speculative decoding | Energy per request on your hardware |
| Better time and place | carbon-aware scheduling, edge offload | Emissions per task |

A cache in front of a router saves the router's cost too; a budget around a cascade stops a retry storm.

## What goes wrong

- **Quality debt:** a lenient gate lets poor small-model answers through. Re-run the evaluation set whenever a
  model, prompt or threshold changes; sample gate passes for human review.
- **Hidden costs:** classifiers, embeddings, indexes and judges use energy too. Measure them.
- **Rebound:** cheaper features invite heavier use. Report total energy beside energy per task.
- **Proxy drift:** cost and speed are not energy. Convert cost results to energy claims only with a stated method.
- **Counting per call, not per task:** escalations and retries vanish from per-call averages.
- **Stale tiers:** new model releases change the trade-offs; re-run the evaluation and record the decision.
