import json
import requests
from pathlib import Path

EMBEDDING_URL = "http://localhost:11434/api/embeddings"
MODEL = "nomic-embed-text"

def generate_embedding(text):
    payload = {
        "model": MODEL,
        "prompt": text
    }

    response = requests.post(EMBEDDING_URL, json=payload)
    response.raise_for_status()

    return response.json()["embedding"]


def main():
    with open("chunks.json", "r", encoding="utf-8") as file:
        chunks = json.load(file)

    for index, chunk in enumerate(chunks, start=1):
        chunk["embedding"] = generate_embedding(chunk["text"])

        if index % 10 == 0 or index == len(chunks):
            print(f"Processed {index}/{len(chunks)} chunks")

    with open("embeddings.json", "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False)

    print("\nEmbedding generation completed!")
    print(f"Total chunks embedded: {len(chunks)}")
    print(f"Vector dimensions: {len(chunks[0]['embedding'])}")
    print("Saved to embeddings.json")


if __name__ == "__main__":
    main()