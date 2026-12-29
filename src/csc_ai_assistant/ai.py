"""Optional AI drafting help.

The core toolkit works fully offline. AI help is used only when the operator
sets their own OPENAI_API_KEY and OPENAI_MODEL environment variables. No key
is stored in this repository and no customer document is sent anywhere by
default.
"""

from __future__ import annotations

import json
import os
import urllib.request


class AIUnavailable(RuntimeError):
    pass


def ai_configured() -> bool:
    return bool(os.environ.get("OPENAI_API_KEY") and os.environ.get("OPENAI_MODEL"))


def improve_draft(text: str, instruction: str = "Make this draft clear and polite.") -> str:
    api_key = os.environ.get("OPENAI_API_KEY", "").strip()
    model = os.environ.get("OPENAI_MODEL", "").strip()
    if not api_key or not model:
        raise AIUnavailable(
            "Set OPENAI_API_KEY and OPENAI_MODEL in your environment to enable AI drafting."
        )
    if not text.strip():
        raise ValueError("text must not be empty.")

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You help draft clear, factual letters for Indian digital "
                    "service work. Never invent names, dates, amounts, rules or "
                    "reference numbers. Keep every fact from the original draft."
                ),
            },
            {"role": "user", "content": f"{instruction}\n\n{text}"},
        ],
    }
    request = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        body = json.loads(response.read().decode("utf-8"))
    return body["choices"][0]["message"]["content"].strip()
