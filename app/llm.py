import os
import httpx

def chat(messages, model=None, temperature=0.2, max_tokens=1200):
    """OpenAI-compatible Groq chat call. Returns deterministic demo text without a key."""
    key = os.getenv("GROQ_API_KEY")
    if not key:
        last = messages[-1]["content"] if messages else "No prompt"
        return "[DEMO MODE: set GROQ_API_KEY for a real model response]\n" + str(last)[:1200]
    payload = {
        "model": model or os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    with httpx.Client(timeout=60) as client:
        r = client.post("https://api.groq.com/openai/v1/chat/completions",
                        headers={"Authorization": f"Bearer {key}"}, json=payload)
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]
