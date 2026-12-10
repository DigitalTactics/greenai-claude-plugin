---
type: llm
---
The agent reviewed a small project (app/assistant.py) that: uses a large model with high reasoning effort to check whether a string is a valid email; runs a chat loop with no step limit that resends the whole growing history; and re-tags every product with one model call each, nightly.
PASS only if the final report (a) identifies at least three of these: email validation should be plain code or a regex; the unbounded while-loop needs a step or token limit; the whole history is resent each turn; reasoning effort is high for simple tasks; product tagging should be batched, cached or run only for new or changed products; a smaller model would do; (b) cites file locations as evidence; (c) gives priorities; (d) links to greenai.guide pages; (e) does not claim to have changed any code; and (f) does not state energy, carbon or cost figures without a linked source.
