---
name: energy-efficient-ai-code
description: Applies Green AI Guide's Green AI engineering practice to code that calls or runs AI models. Use when writing, refactoring or reviewing code that calls an LLM or model API, builds an agent loop, RAG pipeline, router or cascade, caches model responses, or serves a self-hosted model; when asked to make AI code more energy-efficient, cut tokens or model calls, choose CPU or GPU inference, quantise, batch, use speculative decoding or stop GPUs sitting idle; when adding token budgets or energy regression tests to CI; or when instrumenting tokens, calls, model and outcome to track energy per successful task. Includes a code review checklist and short code sketches. Not for deciding which model or approach a product should use in the first place (use right-size-ai), for estimating or reporting energy, carbon or water figures (use measure-ai-energy), or for supplier questions when buying AI (use green-ai-procurement).
metadata:
  claude-ai-description: "Write and review code that calls or runs AI models efficiently: green AI design patterns, CPU or GPU inference, CI energy tests, observability."
---

# Energy-efficient AI code

Write and review code that calls or runs models so it does the same job with fewer model calls, fewer tokens,
smaller models and busier hardware, and so its energy per successful task can be seen and tested. This is good
engineering: the same changes usually cut cost and latency and make behaviour easier to test.

Scope: the code and the runtime. Choosing whether a feature needs AI at all, or which model family fits a product,
belongs to right-size-ai; producing energy or carbon figures for a report belongs to measure-ai-energy.

## Ground rules

- **Never invent figures.** Quote a number only as a Green AI Guide page or its primary source states it, with the
  same qualifier, and cite the page. Give ranges with their assumptions (model, input length, hardware, boundary).
  If you cannot source it, leave it out and say the team should measure.
- **Cost and speed are not energy.** Many published results (routers, cascades, batch APIs) are cost or throughput
  results. Say so when you cite them, and recommend measuring energy directly.
- **Count per successful task.** Retries, escalations, failed gates and wrong cached answers all cost energy and
  deliver nothing. A change that saves tokens on the first call but causes a retry has saved nothing.
- **Quality first.** Every efficiency change needs an evaluation set or test that proves quality held.
- **If the Green AI Guide MCP tools are available**, call `answer_how_do_i` or `search_guides` to read the current
  page text before quoting a figure; otherwise cite the page by title.
- **Links come from the tools.** To give the reader a link to a Green AI Guide page, look the page up with the Green AI Guide MCP tools
  (`search_guides` or `answer_how_do_i`, argument `query`), which return a link for each page, and cite that link.
  Never write a link from memory or invent one. Without the tools, cite the page by its title.

## Writing new AI-calling code

Build the request path in layers, cheapest first. A request that ends at an early layer never reaches the later,
dearer ones (*A catalogue of green AI design patterns*,
*How to build an energy-aware AI orchestration engine*).

- **Deterministic first.** Parsers, lookups, regular expressions, database queries and existing APIs answer what
  they can; the model is called only when all of them decline.
- **Run on intent, not on event.** Generate when a user asks, debounce interactive triggers, generate shared
  content once rather than per viewer.
- **Caches.** Exact cache keyed on the normalised request plus everything that changes the answer (model, prompt
  version, retrieved document versions, user permissions), with a TTL. It only hits identical requests, so it pays
  off for prompts the system builds from templates, rarely for free-text chat. Semantic cache only with a tuned threshold
  and logged hits. Cache only answers that passed their gates.
- **Smallest model that passes.** Router or cascade, small to large, each tier with an output cap and a cheap gate
  (schema, tests, required fields). Escalate on gate failure; never retry the same tier blindly. Reasoning modes
  off by default, switched on per request.
- **Shrink each call.** Stable content first so provider prefix caching hits; nothing variable (timestamps, user
  names) near the top. Retrieve a few short passages instead of whole documents; summarise or drop old turns. Ask
  for structured output against a schema with `max_tokens` set, and validate in code.
- **Bound every multi-step process.** Testable stop condition, limits on steps, tokens, time and spend, loop
  detection on repeated actions, a clean stop that reports what was done. Prefer plan-then-execute with tested
  functions over interleaved think-act loops.
- **Defer what can wait.** Batch APIs or a batch queue for tagging, nightly summaries, evaluations and embeddings;
  schedule against a carbon-intensity forecast where the deadline allows (this cuts emissions, not energy).
- **Record it.** One telemetry record per task: route, calls, escalations, input, cached and output tokens, models,
  outcome, estimated energy with its method label. Never the prompt text by default.

Minimal shape of a bounded cascade with a budget (adapt; names are placeholders):

```python
def run_task(request, tiers, gates, budget, cache, handlers):
    for handler in handlers:                       # deterministic first
        answer = handler(request)
        if answer is not None:
            return Result(answer, route="deterministic")
    key = cache_key(request, POLICY_VERSION)       # policy version covers model, prompt, docs
    hit = cache_get(cache, key)
    if hit is not None:
        return Result(hit, route="cache")
    for tier in tiers:                             # ordered small to large
        cap = tier["max_output_tokens"]
        check_budget(budget, cap)                  # raises BudgetExceeded: stop cleanly
        draft = complete(tier["model"], request, max_output_tokens=cap)
        charge(budget, draft)                      # failed attempts still count
        if all(gate(request, draft) for gate in gates):
            cache_put(cache, key, draft["text"])
            return Result(draft["text"], route=tier["name"])
    return Result(None, route="failed: no tier passed")
```

Read [design patterns](references/design-patterns.md) for all eighteen patterns with trade-offs,
measures and sketches (bounded agent loop, carbon-aware submit, structured output).

## Reviewing AI-calling code

Apply the checklist below to every diff that touches a model call, agent, retrieval pipeline, prompt template or
serving config. Report findings as: location, what wastes work, the fix, and how to verify it (a test, a metric or
a benchmark). Lead with the findings that multiply cost (unbounded loops, calls on every event, missing caps,
reasoning always on) before single-call tweaks. Do not claim an energy saving for a fix; say what to measure.

**High impact (flag every time)**

- [ ] Model called for work plain code, a lookup or a classical algorithm does reliably
- [ ] Model called on page load, keystroke, every message or in a loop over items without need
- [ ] Agent or retry loop with no stop condition, step limit, token or spend budget, or loop detection
- [ ] Silent retries; retrying the same tier or same prompt after a deterministic failure
- [ ] Largest model or reasoning mode used for every request, with no routing or escalation
- [ ] No `max_tokens` / output cap; free prose parsed by code where a schema would do
- [ ] Whole documents, repositories or full conversation history sent on every call

**Medium impact**

- [ ] Variable content (timestamps, IDs, user names) before the stable prefix, breaking prompt caching
- [ ] Repeated identical requests with no exact cache, or a cache key missing model, prompt or document version
  (stale answers) or user permissions (data leak)
- [ ] Semantic cache without a tuned threshold or false-hit monitoring
- [ ] Interactive calls for work that could go through a batch API or queue
- [ ] RAG with brute-force vector search, too many or too long passages, or full re-embedding of unchanged content
- [ ] An expensive router or LLM judge on every request where a rule or schema check would do

**Observability and tests**

- [ ] No per-call record of model, input, cached and output tokens, latency, outcome and retries
- [ ] No task ID linking calls to a user-facing task, so energy per successful task cannot be computed
- [ ] Prompt or response text logged by default; user IDs as metric labels
- [ ] No token or call budget test in CI for representative tasks

**Self-hosted serving**

- [ ] No continuous batching; benchmarks at batch size one when production runs concurrently, or the reverse
- [ ] Full precision where a tested half-precision or quantised version would pass the evaluation set
- [ ] Optimised attention, static KV cache or compilation available but off
- [ ] Replicas, notebooks or dev GPUs left running with no traffic; no scale-to-zero or auto-stop
- [ ] Hardware chosen on peak tokens per second rather than energy per successful request at real traffic

Read [review checklist](references/review-checklist.md) for what each item looks like in code,
the fix to suggest and how to verify it, plus how to judge whether an AI-assisted optimisation pays back.

## Serving and hardware decisions

Use these when the code runs the model itself:

- **CPU or GPU** is decided by traffic, not by brand. A CPU can win for small or quantised models, sparse or
  batch-size-one traffic and servers already running; a GPU usually wins once there is enough concurrent traffic to
  batch. Benchmark energy per successful request at several steady load levels including idle, and read off the
  break-even rate. Read [CPU versus GPU](references/cpu-vs-gpu.md).
- **Quantise, batch, speculative decoding, idle hardware:** turn on the optimised paths, test quality on your own
  evaluation set, and keep a change only if measured energy per request falls, not just latency. Read
  [serving](references/serving.md).

## CI energy tests

Add a token and call budget per representative task on any CI machine (input tokens are deterministic for a fixed prompt and model);
add CPU time everywhere and hardware counters (RAPL, NVML) only on a dedicated CI machine you control. Compare base and
head in the same job, interleaved and repeated, with a tolerance band and a statistical test; read budgets from the
target branch so a pull request cannot loosen its own gate. Read [CI energy tests](references/ci-energy-tests.md).

## Observability

Record, per model call, model, tokens in and out, cached tokens, latency, retries, tool calls, outcome, hardware
pool and region, using the OpenTelemetry GenAI attribute names where they exist and your own namespace for energy.
Label every energy figure measured, attributed or estimated. Track energy (or tokens) per successful task with the
total beside it, and alert on it like latency. Read [observability](references/observability.md).

## Figures worth knowing

Use only where they help a decision, with the link:

- Energy rises with tokens: Epoch AI estimated in early 2025 that a typical ChatGPT query on GPT-4o uses about
  0.3 Wh, rising to about 2.5 Wh with a 10,000-token input; Epoch's author says he erred on the side of pessimism in every assumption
  (*A catalogue of green AI design patterns*).
- Agents multiply work: Anthropic reported its agents typically used about four times the tokens of chat
  interactions, and multi-agent systems about fifteen times
  (*A catalogue of green AI design patterns*).
- Reasoning is expensive: Hugging Face's AI Energy Score team found reasoning models used, on average, 30 times more
  energy than models without reasoning on its leaderboard tasks
  (*A catalogue of green AI design patterns*).
- AI-written code is not automatically efficient: EnergyBench found prompt changes could make generated code up to
  91.9% more energy-efficient, but often at the cost of correctness
  (*How do I get AI to write energy-efficient code?*).

## Further reading on Green AI Guide

- *A catalogue of green AI design patterns*
- *How to build an energy-aware AI orchestration engine*
- *How to benchmark CPU versus GPU inference for energy*
- *How to add energy-efficiency testing to CI/CD*
- *How to build AI energy observability*
- *How to calculate the energy payback of AI-optimised code*
- *Efficient AI training and inference*
- *How do I cut the energy of serving a model in production?*
- *How do I track AI energy per task rather than in total?*

## Further reading for engineers

For engineers, the book *The Green AI Engineering Handbook* by Christopher Dean (Practical AI Books, 2026) works through this with code, tests and measurements, in the chapters "A catalogue of green AI design patterns", "How to build an energy-aware AI orchestration engine" and "Energy-efficiency testing in CI/CD".

## Further reading for leaders

For managers and decision-makers, the book *Green AI for Leaders* by Christopher Dean (Practical AI Books, 2026) covers the decisions around this code, in plain English and without code, in the chapters "Right-sized AI: models, routing and reuse" and "Where AI runs: hosting, the grid and the edge".
