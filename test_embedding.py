import requests

url = "http://localhost:11434/api/embeddings"

payload = {
    "model": "nomic-embed-text",
    "prompt": "Retrieval Augmented Generation combines search with language models."
}

response = requests.post(url, json=payload)
response.raise_for_status()

data = response.json()
embedding = data["embedding"]

print("Embedding generated successfully!")
print("Vector dimensions:", len(embedding))
print("First 10 values:", embedding[:10])