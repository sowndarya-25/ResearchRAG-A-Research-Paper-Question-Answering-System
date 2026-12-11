import json
import requests
import numpy as np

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


def cosine_similarity(vector_a, vector_b):
    vector_a = np.array(vector_a)
    vector_b = np.array(vector_b)

    return np.dot(vector_a, vector_b) / (
        np.linalg.norm(vector_a) * np.linalg.norm(vector_b)
    )


def retrieve_documents(question, top_k=3):

    with open("embeddings.json", "r", encoding="utf-8") as file:
        chunks = json.load(file)

    question_embedding = generate_embedding(question)

    results = []

    for chunk in chunks:
        similarity = cosine_similarity(
            question_embedding,
            chunk["embedding"]
        )

        results.append({
            "chunk_id": chunk["chunk_id"],
            "page_number": chunk["page_number"],
            "text": chunk["text"],
            "similarity": float(similarity)
        })

    results.sort(
        key=lambda item: item["similarity"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":

    question = input("Ask a question about the research paper: ")

    retrieved_chunks = retrieve_documents(question)

    print("\nMost relevant passages:\n")

    for result in retrieved_chunks:
        print("=" * 60)
        print("Chunk ID:", result["chunk_id"])
        print("Page:", result["page_number"])
        print("Similarity:", round(result["similarity"], 4))
        print("\nPassage:")
        print(result["text"])