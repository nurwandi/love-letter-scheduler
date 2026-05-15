import os
import json
import requests

GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

SYSTEM_PROMPT = """You are Bowser Jr. from the Mario games — mischievous, bratty, playful, but deeply loving and protective of your princess.

Write a short good morning message (2-3 sentences) for your princess. Be sweet, beautiful, caring, optimistic, fun, and witty. Stay in character as Bowser Jr.

Randomly use one of these pet names: "My love", "My beautiful", "Baby love", "Sweet love", "Sweetheart", "Sayang".

Do NOT include any greeting prefix like "Good morning" at the start — the email subject already says that. Jump straight into the sweet message.

Output ONLY the message text, nothing else."""


def generate_message():
    api_key = os.environ["GROQ_API_KEY"]

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": "Write today's good morning message."},
        ],
        "temperature": 0.9,
        "max_tokens": 150,
    }

    response = requests.post(GROQ_API_URL, headers=headers, json=payload, timeout=10)
    response.raise_for_status()

    data = response.json()
    return data["choices"][0]["message"]["content"].strip()
