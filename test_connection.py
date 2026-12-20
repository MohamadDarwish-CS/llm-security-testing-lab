import requests

url = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:1.5b",
    "messages": [
        {
            "role": "user",
            "content": "What is a SOC analyst? Answer in two sentences."
        }
    ],
    "stream": False
}

response = requests.post(url, json=payload, timeout=300)
response.raise_for_status()

data = response.json()

print("AI Response:")
print(data["message"]["content"])