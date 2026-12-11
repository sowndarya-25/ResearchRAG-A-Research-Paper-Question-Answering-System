import json
from extract_pdf import extract_text_from_pdf, PDF_PATH


CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200


def create_chunks(pages):
    chunks = []
    chunk_id = 1

    for page in pages:
        text = page["text"]
        page_number = page["page_number"]

        start = 0

        while start < len(text):
            end = min(start + CHUNK_SIZE, len(text))

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page_number": page_number,
                    "text": chunk_text
                })

                chunk_id += 1

            if end == len(text):
                break

            start = end - CHUNK_OVERLAP

    return chunks


if __name__ == "__main__":

    pages = extract_text_from_pdf(PDF_PATH)

    chunks = create_chunks(pages)

    with open("chunks.json", "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=4, ensure_ascii=False)

    print(f"Total pages processed: {len(pages)}")
    print(f"Total chunks created: {len(chunks)}")

    print("\nFirst chunk:")
    print(chunks[0]["text"])

    print("\nFirst chunk metadata:")
    print("Chunk ID:", chunks[0]["chunk_id"])
    print("Page number:", chunks[0]["page_number"])