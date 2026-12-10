# Review checklist for AI-calling code: signs, fixes, verification

Read this when reviewing a diff or codebase that calls models, runs agents, builds retrieval pipelines, or serves
models, and you need the detail behind each item in SKILL.md: what it looks like in code, the fix to suggest and how
to prove the fix worked. Pattern names refer to [design-patterns.md](design-patterns.md).

## Contents

- How to run a review
- Avoidable calls
- Model choice and reasoning
- Call size
- Agents and loops
- Retrieval
- Observability and CI
- Self-hosted serving
- Reviewing AI-written or AI-optimised code
- Reporting findings

## How to run a review

- Find every model call site: SDK clients (`.create(`, `.complete(`, `.generate(`, `messages.`, `chat.`),
  HTTP calls to inference endpoints, embedding calls, agent framework entry points, and serving config files.
- For each, trace what triggers it (user action, event, schedule, loop) and how often.
- Walk the sections below in order: the earlier ones multiply cost, the later ones trim it.
- For each finding, give the location, what wastes work, the fix and how to verify it. Do not promise a
  percentage saving; say what to measure (tokens, calls, energy per successful task).

## Avoidable calls

| Sign in code | Fix | Verify |
|---|---|---|
| Model asked to parse dates, IDs, units, extract fields from fixed formats, answer FAQ entries | Deterministic handler in front; model only when it declines | Share of requests with no model call; error rate of handler answers |
| Model call in a page-load handler, `onChange`, message hook, or per item in a list render | Generate on explicit request, debounce, or generate once and store | Calls per active user; share of results actually opened |
| Same prompt sent repeatedly with no cache | Exact cache keyed on normalised request plus model, prompt version, document versions and permissions, with a TTL | Hit rate; stale-answer reports |
| Cache key built from the user text alone | Add model, prompt version, retrieved document versions and permission scope | Test that a prompt or document change misses the cache |
| Semantic cache with a hard-coded threshold and no false-hit logging | Tune on labelled pairs; log semantic hits separately | False-hit rate on a labelled sample |
| Cache stores answers before validation | Cache only answers that passed their gates | Unit test that a failed gate is not cached |

## Model choice and reasoning

| Sign in code | Fix | Verify |
|---|---|---|
| One large model constant used for every request type | Router or cascade with small-to-large tiers and cheap gates | Quality per tier on an evaluation set; escalation rate; tokens per successful task |
| Reasoning or thinking enabled globally | Off by default; on per request type or after a failed first attempt | Share of requests with reasoning; quality with and without |
| LLM judge on every answer | Schema, tests, required fields, citation checks first; judge only where nothing cheaper works, and charge it to the budget | Judge calls per task |
| Router that itself calls a large model | Rules or a small classifier | Router cost per request against the saving |
| Retry on gate failure at the same tier | Escalate to the next tier, optionally with the rejection reason | Retries per task |

Reasoning modes are worth flagging every time: Hugging Face's AI Energy Score team found reasoning models used, on
average, 30 times more energy than models without reasoning on its leaderboard tasks
([design patterns](https://greenai.guide/engineering/design-patterns/)).

## Call size

| Sign in code | Fix | Verify |
|---|---|---|
| No `max_tokens` or output cap | Set a cap per call type; ask for a schema where code consumes the output | Output tokens per call; truncation rate |
| Free prose parsed with regular expressions | Structured output against a schema, validated in code; fail fast rather than re-asking in prose | Schema-failure rate |
| Timestamp, request ID or user name at the start of the system prompt | Stable content first, variable content last | Cached input tokens as a share of input tokens |
| Full conversation history appended every turn | Summarise or drop old turns; keep only what the next step needs | Input tokens per turn over a long session |
| Whole files or documents pasted into the prompt | Retrieve a few short relevant passages | Input tokens per call; answer quality |

Long inputs matter: Epoch AI estimated that a typical ChatGPT query on GPT-4o of about 0.3 Wh rises to about 2.5 Wh
with a 10,000-token input ([design patterns](https://greenai.guide/engineering/design-patterns/)).

## Agents and loops

| Sign in code | Fix | Verify |
|---|---|---|
| `while True` or `while not done` around model calls | Testable stop condition plus step, token, time and spend limits | Share of runs ended by a limit; steps per completed task |
| Same tool called with the same arguments repeatedly | Loop detection on action fingerprints; stop and report | Repeated-action stops in logs |
| `except: retry` around model calls with no limit | Bounded retries with backoff, counted in the budget; no silent retries | Retries per task |
| Budget exceeded leads to silent retry or empty answer | Clean stop that returns what was done and says why | Test of the budget path |
| Interleaved think-act loop for a task with known steps | Plan once as calls to tested functions; code executes the plan | Model calls and tokens per task |
| Multi-agent design for a single-agent task | Justify each extra agent with evaluation results | Tokens per successful task against a single-agent baseline |

## Retrieval

| Sign in code | Fix | Verify |
|---|---|---|
| Brute-force similarity over every stored vector | Approximate nearest-neighbour index | Query latency and recall on a labelled set |
| Large top-k, long chunks "to be safe" | Short chunks, reranking, metadata filters, small top-k | Input tokens per answer against answer quality |
| Nightly full re-embed | Re-embed only new or changed content | Embedding calls per run |
| Large embedding model by default | Test a small one on your data | Retrieval recall for both |

## Observability and CI

| Sign in code | Fix | Verify |
|---|---|---|
| No record of tokens, model, latency, outcome per call | Span per call with GenAI attributes and token counters (see [observability.md](observability.md)) | Dashboard shows tokens per successful task |
| No task ID tying calls together | Task span or ID; outcome counter per task | Energy or tokens per successful task computable |
| Prompt or response text logged by default | Counts, not content; content opt-in, access-controlled, short expiry | Log sample review |
| User or request IDs as metric labels | Spans only | Series count |
| Energy figure with no method label, or invented coefficients | Label measured, attributed or estimated; no coefficients, no estimate | Code review of the estimate |
| No CI check on tokens or calls for representative tasks | Token and call budget per task, read from the target branch (see [ci-energy-tests.md](ci-energy-tests.md)) | CI fails on a deliberate prompt bloat |

## Self-hosted serving

| Sign in config or code | Fix | Verify |
|---|---|---|
| Plain framework `generate()` loop behind an HTTP handler, one request at a time | Inference server with continuous batching | Energy per successful request at real concurrency |
| Full-precision weights | Half precision or a tested quantised build | Evaluation score and energy per request, same hardware and load |
| Efficient attention, static KV cache or compilation available but off | Turn on; warm up before measuring | Energy per request before and after |
| Minimum replicas above zero on non-production; notebooks with no idle timeout | Scale to zero out of hours; auto-stop; destroy dates | Idle GPU-hours per team |
| Hardware chosen from peak tokens per second | Benchmark energy per successful request at several load levels including idle (see [cpu-vs-gpu.md](cpu-vs-gpu.md)) | Break-even rate against real traffic |
| Speculative decoding enabled on speed results alone | Measure energy per request; check draft acceptance on production-like traffic | Energy per request with and without |

## Reviewing AI-written or AI-optimised code

- **Do not assume generated code is efficient.** EnergyBench found prompt changes could make generated code up to
  91.9% more energy-efficient, but often at the cost of correctness; efficient but wrong is worth nothing
  ([get AI to write energy-efficient code](https://greenai.guide/how-do-i/get-ai-to-write-energy-efficient-code/)).
  Look for queries inside loops, needless copies, repeated work, whole-file loads where streaming would do.
- **Prompt for the constraint, keep the full specification, run the tests, measure before and after** on the same
  machine. Faster is not always greener: measure energy where you can, at least runtime and memory.
- **Check the payback before optimising.** An AI-assisted optimisation pays back only when saving per execution
  times executions over the code's life exceeds the energy of the model calls, the engineer's machine and the
  verification runs. In greenai.guide's worked example, a hot path called five million times a day pays back in about
  1 to 40 days, while the same effort on a script that runs once a day would take decades or longer
  ([energy payback](https://greenai.guide/engineering/energy-payback/)). Profile first, compute the ceiling on the
  saving, cap the assistant session in proportion, and bank the saving by scaling down capacity.
- **Keep the assistant's own footprint down:** focused context instead of whole repositories, a smaller model for
  routine edits, step limits on agent modes, small reviewed steps
  ([coding assistant with a smaller footprint](https://greenai.guide/how-do-i/use-an-ai-coding-assistant-with-a-smaller-footprint/)).

## Reporting findings

Group by impact (multipliers first), then by file. For each finding:

```text
[high] src/support/agent.py run_agent()  Agent loop has no step or token limit; a stuck run calls the model until timeout.
Fix: add a stop condition, a step limit and a per-task token budget; stop cleanly with a reason (bounded agent loop).
Verify: unit test that a looping fake model stops at the limit; track steps per completed task.
```

End with the two or three measurements the team should add so the next review can see the effect: tokens and calls
per successful task, the share of tasks with no model call, and energy per successful request for self-hosted
serving.
