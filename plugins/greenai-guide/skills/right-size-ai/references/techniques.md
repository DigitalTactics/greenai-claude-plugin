# Techniques: routing, caching, batching, reasoning, output, context, agents, triggers

Read this when applying a technique from the SKILL.md checklist and you need how to do it, when it fits and what can
go wrong. Every technique is judged by cost, tokens or energy per successful task.

## Contents

- Routing and cascades
- Caching
- Batching
- Reasoning modes
- Output length
- Context and conversation history
- Prompts
- Agents
- Features that run only when needed
- Images and video
- Rebound

## Routing and cascades

What: send each request to the cheapest model likely to handle it well; escalate only when needed.

| Design | How it works | When to use | Trade-off |
|---|---|---|---|
| Rules | Route by request type, length or channel | Request types are distinct and known | Easy to understand; coarse |
| Difficulty classifier | A small model predicts difficulty and picks a model | Mixed traffic with no clear type field | Classifier needs training data |
| Cascade | Try small; escalate on a failed check or low confidence | A cheap, reliable check exists (tests, schema, field present, model says unsure) | Failed attempts cost extra |
| Learned router | Trained on which model did well on which request | High volume, data on past outcomes | Needs retraining when models change |

The RouteLLM study reported cost reductions of more than half in some cases without lowering response quality
([greenai.guide](https://greenai.guide/how-do-i/set-up-model-routing/)).

Steps: build an evaluation set with a pass mark; measure how often the small model passes alone; choose a design;
tune the threshold on the evaluation set; track cost per successful task including escalations; re-tune when either
model changes.

Watch for: measuring per call (a failed small attempt plus a big retry can cost more than going straight to the big
model, a real risk in agentic systems); pushing the choice onto users; a high escalation rate, which means the small
model is not earning its place for that task.

## Caching

Two layers, used together ([greenai.guide](https://greenai.guide/how-do-i/cache-llm-calls/)):

- **Provider prompt caching** reuses the processed form of an identical prompt prefix. Put stable instructions and
  reference documents first and the changing question last. Anthropic's documentation prices cache reads at a
  tenth of normal input tokens; OpenAI enables prompt caching by default for supported models. Check the
  provider's current documentation for how to mark and how long the cache lasts.
- **Response caching** in the application returns a stored answer for an identical request. Suits FAQs,
  classification of repeated items and agents that re-ask identical questions.
- **Semantic caching** matches similar rather than identical requests. Saves more but can return a wrong answer
  for a subtly different question: test on real near-duplicates, and avoid it where the cost of a wrong answer is
  high.

Watch for: timestamps, user names or request IDs at the top of the prompt (they break the prefix); caching for
ever (set expiry to how fast the answer goes stale); not logging hit rates and input tokens.

## Batching

- **Live traffic on self-hosted models:** serve with an engine that supports continuous batching rather than a
  one-request-per-call loop. Kwon and colleagues reported that vLLM improved throughput 2 to 4 times at the same
  latency compared with earlier systems ([greenai.guide](https://greenai.guide/how-do-i/batch-ai-requests/)).
- **Work that can wait** (overnight summaries, tagging an archive, scoring a dataset): queue it, process in bulk,
  use the provider's batch interface for hosted models, and run it where and when the grid is cleaner.

Watch for: batches so large they hurt interactive latency; padding waste from mixing very short and very long
inputs; batch servers left running between jobs. Serving-level tuning belongs to the energy-efficient-ai-code skill.

## Reasoning modes

Use a reasoning or "thinking" mode for multi-step maths or logic, tricky debugging and careful analysis where the
standard answer falls short. Leave it off for facts, rewording, emails, summaries, first drafts and creative
writing. Where a model offers an effort setting, use the lowest level that passes the tests.

In tests of open models, three models with reasoning switched on used between 150 and 700 times more energy than
with it off ([greenai.guide](https://greenai.guide/how-do-i/use-reasoning-modes-only-when-needed/)). Commercial
services do not publish comparable figures, so state that caveat when quoting it.

Watch for: reasoning on by default because it feels smarter; apps that switch mode automatically (check and
override for simple tasks); "explain your reasoning" in a pipeline where nobody reads the explanation.

## Output length

- Set maximum output tokens **per feature**, not one generous global value.
- State format and length in the prompt ("return only the category name", "three bullet points"); the model then
  plans a short answer instead of being cut off.
- Use structured output against a schema when code only needs fields.
- Add stop sequences where the answer has a natural end marker.
- Detect answers cut off by the limit and handle them; an automatic retry with a higher limit costs more than
  getting the length right.
- Log output tokens per feature so the wordiest features are visible.

Energy grows linearly with generation length, in Delavande, Pierrard and Luccioni's measurements
([greenai.guide](https://greenai.guide/how-do-i/limit-how-much-an-llm-writes/)).

## Context and conversation history

Most chat features resend the whole conversation every turn, so input grows with every message.

- Keep a sliding window of the last few turns verbatim.
- Compress older turns into a running summary of decisions and facts (a small model or plain code can do it); test
  that answers stay correct after summarising.
- Retrieve earlier messages or documents only when relevant to the new question; do not re-attach the same
  document every turn.
- Cache the fixed system prompt.
- Offer a "new topic" action that starts a clean context.
- Log input tokens per turn.

Guide: [stop resending the whole conversation](https://greenai.guide/how-do-i/stop-resending-the-whole-conversation/).

## Prompts

Short, specific, right first time: state task, audience and format in the first line; set a length; paste only the
paragraphs the task needs; give one example if the task is unusual; correct a near-miss with a short follow-up
rather than starting again. For people using chat tools: refine rather than regenerate, and set a stopping rule for
attempts before rethinking the brief. Guide:
[write prompts that use less energy](https://greenai.guide/how-do-i/write-prompts-that-use-less-energy/).

## Agents

Guardrails for every agent before production
([greenai.guide](https://greenai.guide/how-do-i/stop-ai-agents-wasting-tokens/)):

| Guardrail | What it does |
|---|---|
| Stop condition | A testable success check that ends the run as soon as the goal is met, not a fixed iteration count |
| Step limit | Caps model calls per run (for example `max_turns` in the OpenAI Agents SDK) |
| Token or spend budget | Stops or escalates when a run passes a set cost |
| Time limit | Ends runs that take far longer than expected |
| Loop detection | Flags repeated tool calls or near-identical messages between agents |
| External observer | A cheap process or a person that can stop the run |
| Context trimming | Carries summaries forward, not whole documents, logs and tool outputs |

Limits must fail safely: stop and report what was done, never silently retry. Also: cache repeated questions, use
plain code for decisions a rule can make, use small models for simple sub-tasks, and log tokens per completed task
including retries and failed runs.

Waste patterns to look for: loops, over-checking every step with another model call where a simple test would do,
context bloat, retry storms (sometimes on ever larger models) and over-delegation to many agents. Evidence:
[agentic AI and token waste](https://greenai.guide/articles/agentic-ai-and-token-waste/).

## Features that run only when needed

Product decisions about when a model fires often matter more than which model it is
([greenai.guide](https://greenai.guide/how-do-i/design-ai-features-that-dont-run-needlessly/)).

- List every place the product calls a model and what triggers each call.
- Make calls user-initiated (a "Summarise" button) where automatic results are often ignored.
- Generate shared content (product descriptions, help answers, translations) once and cache it, not per user or
  per view; do not pre-generate "in case" for a whole catalogue.
- Trigger background agents on real events, not timers.
- Let users switch AI features off and remember the choice.
- Measure adoption by results used, not calls made, and retire features few people use.

## Images and video

Image generation was the most energy-intensive task in Luccioni, Jernite and Strubell's 2024 study, and video
produces many frames per clip ([greenai.guide](https://greenai.guide/practice/use-ai-efficiently/)). Sketch or
describe first, generate at the resolution and length needed, upscale only the one kept, reuse existing images, and
do not generate decorative images by default.

## Rebound

Cheaper AI tends to be used more. Report totals alongside per-task figures, budget compute, tokens or spend per team
or service, retire freed capacity, make reinvestment a decision, and ask whether each new use is needed. The IEA
projects data-centre electricity use to more than double between 2024 and 2030, even as each request gets cheaper
([greenai.guide](https://greenai.guide/how-do-i/stop-efficiency-gains-being-cancelled-out/)).
