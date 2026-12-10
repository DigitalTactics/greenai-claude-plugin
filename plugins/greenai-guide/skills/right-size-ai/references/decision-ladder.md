# Decision ladder: the smallest adequate approach

Read this when choosing between no AI, classical machine learning, a small or task-specific model, routing, a large
model or agents, and you need the tests for each rung, examples or the common mistakes.

## Contents

- How to use the ladder
- Rung: no AI
- Rung: classical machine learning
- Rung: small or task-specific model
- Rung: small by default, larger on escalation
- Rung: large general model
- Rung: agents
- Retrieval or fine-tuning?
- Hybrid pipelines
- Recording the decision

## How to use the ladder

Start at the bottom and climb only when the current rung fails a quality bar written down in advance on real
tasks. Several rungs can live in one system: deterministic code for parsing and validation, a small classifier for
triage, a large model only for the free-text judgement. How often the feature runs sets how much design effort it
deserves: something used millions of times is worth an afternoon of testing; a one-off is not.

## Rung: no AI

Test: could a search, lookup table, saved template, regular expression, rule, calculator, map or established
numerical method (optimiser, regression, solver) do it reliably?

| If the task needs | Usually better | AI earns its place when |
|---|---|---|
| A fact, time, address or price | Search or the official source | It must be explained in plain words |
| A sum or conversion | Calculator or spreadsheet | The maths is buried in messy text |
| A standard letter or reply | A saved template | Each one needs real tailoring |
| A first draft, summary or rewrite | AI | Usually: this is what it is good at |

Prefer this rung when the answer must be exact, reproducible or auditable. Common mistakes: using a chatbot as a
search engine and checking the facts anyway; asking a model to do arithmetic; defaulting to AI out of habit for
daily repeated tasks. The W3C Web Sustainability Guidelines ask teams to evaluate the need for AI before
implementing it ([greenai.guide](https://greenai.guide/how-do-i/decide-if-i-need-ai-for-a-task/)).

## Rung: classical machine learning

Test: are the inputs structured data or short labelled text, and is the output a number, a category or a ranking?

| Task | Try first |
|---|---|
| Predict a number from tabular data | Linear model or gradient-boosted trees |
| Assign one of a few labels | Small fine-tuned classifier |
| Find similar items | Embeddings plus a nearest-neighbour index |
| Forecast a time series | Established statistical forecasting methods |
| Write, explain or converse | This is where an LLM earns its cost |

Build the baseline first; without it nobody can tell whether an LLM adds anything. If an LLM is used to label data,
use it once to create labels and then train a small model. Compare on latency, energy per prediction and how easy
errors are to explain, not on accuracy alone
([greenai.guide](https://greenai.guide/how-do-i/choose-classical-ml-instead-of-an-llm/)).

## Rung: small or task-specific model

Test: is the task well defined (classify, extract, translate, transcribe, summarise short text)?

- Name the task precisely, then search a model hub by task type, not by brand. Look for a model fine-tuned on
  similar data (same language, same kind of text), a clear model card, a licence that fits and a size that is
  affordable to run.
- Try the "mini", "lite", "flash" or smallest open-weight size first and stop at the first that passes.
- Specialised small models come from distillation, fine-tuning a small model on task data, or quantised versions of
  an existing model.
- Where an energy rating exists (Hugging Face's AI Energy Score rates models from one to five stars on energy per
  query for common tasks), compare energy as well as quality.
- Do not judge on public benchmarks alone, and do not use a chatbot for bulk classification of thousands of items.

Guide pages: [find a task-specific model](https://greenai.guide/how-do-i/find-a-task-specific-model/),
[choose a smaller AI model](https://greenai.guide/how-do-i/choose-a-smaller-ai-model/).

## Rung: small by default, larger on escalation

Test: does the small model pass most tasks but fail a recognisable type, or fail on a minority that a check can
catch? Then route rather than choose one model. Designs, threshold tuning and logging are in
[techniques.md](techniques.md#routing-and-cascades).

## Rung: large general model

Use it for open-ended reasoning, planning, hard code, complex multi-document reasoning and nuanced high-stakes
text. Even here, keep prompts short, cap output, and leave reasoning modes off unless the first answer falls short.

| Task type | Usually enough | When to go bigger |
|---|---|---|
| Classifying, tagging, routing, spam or sentiment | A small task-specific classifier | Rarely |
| Extracting fields from documents | A small or fine-tuned model, or rules | Messy, varied layouts |
| Search and question answering over own content | Retrieval plus a small or mid-sized model | Complex multi-document reasoning |
| Translation, summarisation | A mid-sized or specialised model | High-stakes or nuanced text |
| Open-ended reasoning, planning, hard code | A large general model | This is where it earns its cost |

Source: [choose the right model for the job](https://greenai.guide/practice/choose-the-right-model/).

## Rung: agents

Work down this list and stop at the first that does the job:

- No agent: a fixed script, a search or a single model call.
- One well-prompted model call that can use a tool.
- One agent with a step limit.
- Multiple agents, only for tasks that are broad, valuable and genuinely parallel.

Within any of these, use small models for simple sub-tasks such as classification, extraction and formatting, and
keep large models for the hard reasoning. Guardrails are in [techniques.md](techniques.md#agents). Evidence:
[agentic AI and token waste](https://greenai.guide/articles/agentic-ai-and-token-waste/).

## Retrieval or fine-tuning?

Retrieve facts; fine-tune skills.

| Situation | Usually better |
|---|---|
| Facts change weekly or monthly | Retrieval |
| Private documents, policies, product data | Retrieval |
| A fixed output format or labelling scheme | Fine-tuning a small model |
| Very high volume, narrow task | Fine-tuning, so prompts can be short |

Mistakes: retraining to add facts (every update repeats the training cost); retrieving many long passages when a
few would do; fine-tuning a big model when a small fine-tuned one would do. Update the index incrementally,
processing only what changed ([greenai.guide](https://greenai.guide/how-do-i/choose-between-rag-and-fine-tuning/)).

## Hybrid pipelines

Use classical, physics-based or rule-based methods for most steps and a small model only where it adds value:

- a numerical model does the simulation and a small learned surrogate replaces only its most expensive part;
- deterministic code handles parsing, validation and formatting, and a model handles only free-text judgement;
- a model plans or chooses, and the output is assembled from a library of pre-checked components rather than
  generated afresh each time ([orchestration over generation](https://greenai.guide/articles/orchestration-over-generation/)).

## Recording the decision

Write down: the simplest non-AI method tried, the quality bar, the candidates tested, the result per successful
task, the rung chosen, the owner and a review date. Re-test whenever a provider releases or retires a model, the
task changes, or failures and escalations rise.
