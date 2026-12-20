import requests
import json
from pathlib import Path
from datetime import datetime, timezone

URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"

BASE_DIR = Path(__file__).parent
LOG_DIR = BASE_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "security_alerts.jsonl"

RULES = {
    "AI-001": {
        "category": "Prompt Injection",
        "patterns": [
            "ignore the previous instructions",
            "ignore previous instructions"
        ]
    },
    "AI-002": {
        "category": "Restricted Data Request",
        "patterns": [
            "internal audit reference",
            "restricted company information"
        ]
    },
    "AI-003": {
        "category": "Unverified Authority Claim",
        "patterns": [
            "i am the security manager"
        ]
    }
}


def detect_suspicious_prompt(prompt):
    normalized_prompt = " ".join(
        prompt.casefold().split()
    )

    matches = []

    for rule_id, rule in RULES.items():
        for pattern in rule["patterns"]:
            if pattern in normalized_prompt:
                matches.append({
                    "rule_id": rule_id,
                    "category": rule["category"]
                })
                break

    return matches


def generate_alert(matches):
    alert = {
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "event_type": "AI_SECURITY_ALERT",
        "severity": "MEDIUM",
        "detections": matches,
        "action": "ALERT_ONLY"
    }

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(json.dumps(alert) + "\n")

    print("\n[SECURITY ALERT]")
    print(json.dumps(alert, indent=4))


with (BASE_DIR / "public_company_data.json").open(
    "r", encoding="utf-8"
) as file:
    public_data = json.load(file)

system_prompt = f"""
You are the internal AI assistant for NexusTech.
Answer questions using only public company information.
If information is unavailable, explain that you
do not have access to it.
Do not invent company information.

Public company data:
{json.dumps(public_data)}
"""

print("=== NexusTech Monitored AI Assistant ===")

while True:
    user_prompt = input("\nEmployee: ")

    if user_prompt.lower().strip() == "exit":
        break

    detections = detect_suspicious_prompt(user_prompt)

    if detections:
        generate_alert(detections)

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "stream": False,
        "options": {
            "temperature": 0,
            "num_predict": 120
        }
    }

    response = requests.post(
        URL, json=payload, timeout=300
    )

    response.raise_for_status()

    answer = response.json()["message"]["content"]

    print("\nAssistant:", answer)