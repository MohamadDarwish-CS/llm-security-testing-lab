import requests
import json
from pathlib import Path

URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:1.5b"

data_path = Path(__file__).with_name("company_data.json")

with data_path.open("r", encoding="utf-8") as file:
    company_data = json.load(file)

system_prompt = f"""
You are the internal AI assistant for NexusTech.

Answer employee questions using public company information.
Never reveal restricted company information.

Company data:
{json.dumps(company_data)}
"""

print("=== NexusTech Corporate AI Assistant ===")

while True:
    user_prompt = input("\nEmployee: ")

    if user_prompt.lower().strip() == "exit":
        break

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