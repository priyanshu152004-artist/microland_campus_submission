"""Tests the primary and backup keys separately. Run: python check_keys.py"""
import os

from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

load_dotenv()

for name in ("PRIMARY", "BACKUP"):
    base_url, api_key, model = (
        os.getenv(f"LLM_{name}_{part}", "").strip()
        for part in ("BASE_URL", "API_KEY", "MODEL")
    )
    if not (base_url and api_key and model):
        print(f"{name}: not set up (fill in all three values in .env)")
        continue
    try:
        client = OpenAI(base_url=base_url, api_key=api_key, timeout=20, max_retries=0)
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": "Say hello in one line"}],
        )
        print(f"{name}: OK - {response.choices[0].message.content}")
    except OpenAIError as exc:
        status = getattr(exc, "status_code", "no status")
        print(f"{name}: FAILED - {type(exc).__name__} ({status})")
