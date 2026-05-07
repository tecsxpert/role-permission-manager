import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

data = {
    "model": "llama-3.3-70b-versatile",
    "messages": [
        {"role": "user", "content": "Explain RBAC in one sentence"}
    ]
}

try:
    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    print("✅ API WORKING")
    print(result["choices"][0]["message"]["content"])

except Exception as e:
    print("❌ ERROR:", e)