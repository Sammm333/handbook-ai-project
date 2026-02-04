import os
import requests

GROK_API_KEY = os.getenv("XAI_API_KEY")

API_URL = "https://api.x.ai/v1/chat/completions"

def call_llm(messages):
    headers = {
        "Authorization": f"Bearer {GROK_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "grok-4-1-fast-reasoning",
        "messages": messages,
        "temperature": 0.3,
        "max_tokens": 2000
    }

    response = requests.post(API_URL, headers=headers, json=payload, timeout=60)
    
    print(f"Status Code: {response.status_code}")
    print(f"Response Text: {response.text}")
    
    response.raise_for_status()

    return response.json()["choices"][0]["message"]["content"]