---
tags: [trigger]
max_turns: 8
allowed_tools: [Read, Glob, Grep, Skill]
---

Please review this code for energy efficiency and suggest improvements:

```python
from anthropic import Anthropic
client = Anthropic()

def summarise_all(tickets, history):
    out = []
    for t in tickets:
        for attempt in range(5):
            r = client.messages.create(
                model="claude-opus-4-1", max_tokens=8000,
                messages=history + [{"role": "user", "content": f"Summarise: {t}"}])
            if r.content:
                break
        out.append(r.content[0].text)
    return out
```
