
"""
ULTRON AI - Hybrid AI Connectivity Test

Implementation project: Hithesh Raj
Cloud: NVIDIA NIM via OmniRoute
Local: Ollama
"""

import os
import requests

CLOUD_URL = "http://127.0.0.1:20128/v1/chat/completions"
LOCAL_URL = "http://127.0.0.1:11434/api/chat"

CLOUD_MODEL = "jarvis-free"
LOCAL_MODEL = "qwen3.5:2b"

API_KEY = os.getenv("OMNIROUTE_API_KEY", "")


def cloud_ai(prompt):
    headers = {"Content-Type": "application/json"}

    if API_KEY:
        headers["Authorization"] = f"Bearer {API_KEY}"

    payload = {
        "model": CLOUD_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": 300,
        "stream": False
    }

    response = requests.post(
        CLOUD_URL,
        headers=headers,
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]


def local_ai(prompt):
    payload = {
        "model": LOCAL_MODEL,
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }

    response = requests.post(
        LOCAL_URL,
        json=payload,
        timeout=120
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


def ask_ultron(prompt):
    try:
        print("[ULTRON] Connecting to cloud AI...")
        answer = cloud_ai(prompt)

        if not answer or not answer.strip():
            raise ValueError("Empty cloud response")

        print("[STATUS] Cloud AI connected.")
        return answer

    except Exception as error:
        print(f"[WARNING] Cloud unavailable: {error}")
        print("[ULTRON] Switching to local AI...")

        try:
            answer = local_ai(prompt)
            print("[STATUS] Local AI connected.")
            return answer

        except Exception as error:
            print(f"[ERROR] Local AI unavailable: {error}")
            return "Both AI services are unavailable."


def main():
    print("=" * 45)
    print("     ULTRON AI - HYBRID INTELLIGENCE")
    print("=" * 45)

    while True:
        prompt = input("\nYOU: ").strip()

        if prompt.lower() in ("exit", "quit"):
            print("[ULTRON] System shutting down.")
            break

        if not prompt:
            continue

        answer = ask_ultron(prompt)
        print(f"\nULTRON: {answer}")


if __name__ == "__main__":
    main()
