"""Shared LLM access: ask for JSON, validate it, retry, then use the backup."""
import json
import logging
import os

from openai import OpenAI, OpenAIError

log = logging.getLogger(__name__)
TRIES_PER_PROVIDER = 2


class LLMError(Exception):
    """No usable answer. The message is safe to show to users."""


def _provider(name):
    """Read one provider's settings, or return None if any are missing."""
    settings = {
        key: os.getenv(f"LLM_{name}_{key.upper()}", "").strip()
        for key in ("base_url", "api_key", "model")
    }
    return settings if all(settings.values()) else None


def _call(settings, messages):
    client = OpenAI(
        base_url=settings["base_url"], api_key=settings["api_key"],
        timeout=30, max_retries=0,
    )
    response = client.chat.completions.create(
        model=settings["model"], messages=messages,
        response_format={"type": "json_object"},
    )
    text = (response.choices[0].message.content or "") if response.choices else ""
    if os.getenv("LLM_SIMULATE_BAD_OUTPUT") == "1":
        text = text[: len(text) // 2]  # cut the real reply in half: broken JSON
    return text


def ask_json(system, prompt, validate):
    """Return validated data from the LLM, or raise LLMError.

    validate(data) must return the clean data, or raise ValueError saying what
    is wrong. That message is sent back to the LLM so it can correct itself.
    """
    configured = bad_output = False
    for name in ("PRIMARY", "BACKUP"):
        settings = _provider(name)
        if settings is None:
            continue
        configured = True
        messages = [
            {"role": "system", "content": system + "\nReply with one JSON object only."},
            {"role": "user", "content": prompt},
        ]
        for attempt in range(1, TRIES_PER_PROVIDER + 1):
            try:
                text = _call(settings, messages)
            except OpenAIError as exc:
                log.warning("%s LLM failed: %s", name, type(exc).__name__)
                break  # timeout, rate limit, bad key: go to the backup
            try:
                return validate(json.loads(text))
            except ValueError as exc:  # json.JSONDecodeError is a ValueError
                bad_output = True
                log.warning("%s LLM bad output, try %d: %s", name, attempt, exc)
                messages += [
                    {"role": "assistant", "content": text or "(empty)"},
                    {"role": "user", "content": f"That was invalid: {exc}. Send the full corrected JSON."},
                ]

    if not configured:
        raise LLMError("No LLM is set up. Add your keys and models to the .env file.")
    if bad_output:
        raise LLMError("The AI returned an answer we could not use, so nothing was saved. Please try again.")
    raise LLMError("The AI service is busy or unreachable. Please try again in a minute.")
