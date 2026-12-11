import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:3b",
    "messages": [
        {
            "role": "user",
            "content": "Explain Retrieval Augmented Generation in simple words."
        }
    ],
    "stream": False
}

response = requests.post(OLLAMA_URL, json=payload)
response.raise_for_status()

result = response.json()

print(result["message"]["content"])