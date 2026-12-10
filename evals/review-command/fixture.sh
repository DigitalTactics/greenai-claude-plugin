#!/bin/sh
# Small project with obvious AI waste for /green-ai-review to find.
mkdir -p app
cat > app/assistant.py <<'PY'
import openai

client = openai.OpenAI()
HISTORY = []

def is_valid_email(text):
    r = client.chat.completions.create(
        model="gpt-5", reasoning_effort="high",
        messages=[{"role": "user", "content": f"Answer yes or no: is {text} a valid email address?"}])
    return "yes" in r.choices[0].message.content.lower()

def chat(user_message):
    HISTORY.append({"role": "user", "content": user_message})
    while True:
        r = client.chat.completions.create(model="gpt-5", reasoning_effort="high", messages=HISTORY)
        msg = r.choices[0].message
        HISTORY.append(msg)
        if not msg.tool_calls:
            return msg.content

def tag_products(products):
    return [client.chat.completions.create(model="gpt-5",
            messages=[{"role": "user", "content": f"Give three tags for: {p}"}]).choices[0].message.content
            for p in products]
PY
cat > README.md <<'MD'
# Shop assistant
Runs nightly: tags every product in the catalogue again, then serves the chat assistant.
MD
