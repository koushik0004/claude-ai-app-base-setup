#!/usr/bin/env python3
import os, requests, json
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))
key = os.getenv("OPENROUTER_API_KEY")
if not key:
    print("Set OPENROUTER_API_KEY first")
    exit(1)

print("🤖 OpenRouter Desktop Agent (type 'exit' to quit)")
while True:
    msg = input("\n> ")
    if msg in ["exit", "quit"]:
        break

    try:
        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json={
                "model": "nvidia/nemotron-3-super-120b-a12b:free",
                "messages": [{"role": "user", "content": msg}],
                "max_tokens": 512
            },
            timeout=30
        )
        r.raise_for_status()
        print(r.json()["choices"][0]["message"]["content"])
    except Exception as e:
        print(f"Error: {e}")
        if hasattr(r, 'text'):
            print(f"Response: {r.text}")