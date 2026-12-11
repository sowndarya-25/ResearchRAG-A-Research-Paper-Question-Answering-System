import requests
from retriever import retrieve_documents

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen2.5:3b"

SIMILARITY_THRESHOLD = 0.55


def generate_answer(question, retrieved_chunks):

    if not retrieved_chunks:
        return "The answer is not available in the provided document."

    best_score = retrieved_chunks[0]["similarity"]

    if best_score < SIMILARITY_THRESHOLD:
        return "The answer is not available in the provided document."

    context = ""

    for chunk in retrieved_chunks:
        context += (
            f"\nSource: Page {chunk['page_number']}\n"
            f"Passage: {chunk['text']}\n"
        )

    prompt = f"""
You are a research paper question-answering assistant.

Answer using ONLY the information in the provided context.

Rules:
1. Never use outside knowledge.
2. Never invent facts.
3. If the answer is unavailable, respond exactly:
The answer is not available in the provided document.
4. Include page citations in factual paragraphs.
5. Use the format [Page X].

CONTEXT:
{context}

QUESTION:
{question}

ANSWER:
"""

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=180
    )

    response.raise_for_status()

    answer = response.json()["message"]["content"]

    pages = sorted(set(
        chunk["page_number"]
        for chunk in retrieved_chunks
    ))

    if not any(
        f"[Page {page}]" in answer
        for page in pages
    ):
        answer += "\n\nSources: " + ", ".join(
            f"[Page {page}]"
            for page in pages
        )

    return answer


def main():

    print("RESEARCH PAPER QUESTION ANSWERING SYSTEM")

    question = input("\nEnter your question: ").strip()

    if not question:
        print("Please enter a valid question.")
        return

    try:
        retrieved_chunks = retrieve_documents(
            question,
            top_k=3
        )

        answer = generate_answer(
            question,
            retrieved_chunks
        )

        print("\nGENERATED ANSWER\n")
        print(answer)

        print("\nRETRIEVED SOURCES\n")

        for chunk in retrieved_chunks:
            print(f"\nPage: {chunk['page_number']}")
            print(f"Similarity: {chunk['similarity']:.4f}")
            print(chunk["text"][:500])
            print("-" * 50)

    except requests.RequestException as error:
        print("Ollama connection error:", error)


if __name__ == "__main__":
    main()