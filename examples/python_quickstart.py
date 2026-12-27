"""ReplyPilot AI - Python quick start.

Usage:
    pip install httpx
    set RAPIDAPI_KEY=your_key   (PowerShell: $env:RAPIDAPI_KEY="your_key")
    python examples/python_quickstart.py
"""
import os

import httpx

RAPIDAPI_KEY = os.environ.get("RAPIDAPI_KEY")
if not RAPIDAPI_KEY:
    raise SystemExit("Set RAPIDAPI_KEY to your RapidAPI key (subscribe to a plan first).")

BASE = "https://replypilot-ai.p.rapidapi.com"
HEADERS = {
    "Content-Type": "application/json",
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": "replypilot-ai.p.rapidapi.com",
}


def call(endpoint: str, message: str) -> dict:
    response = httpx.post(BASE + endpoint, headers=HEADERS, json={"message": message}, timeout=30)
    payload = response.json()
    if response.status_code >= 400:
        raise RuntimeError(f"{endpoint} failed with HTTP {response.status_code}: {payload}")
    return payload["data"]


if __name__ == "__main__":
    print("classify:", call(
        "/api/v1/classify",
        "My order is 5 days late and I want a refund if it is not here tomorrow.",
    ))
    print("summary:", call(
        "/api/v1/summarize",
        "Customer: My order is 5 days late.\nAgent: Sorry, let me check.\nCustomer: I want a refund if it is not here tomorrow.",
    ))
    print("draft:", call(
        "/api/v1/draft-reply",
        "Do you integrate with Zendesk, and what does the ULTRA plan cost per year?",
    ))
