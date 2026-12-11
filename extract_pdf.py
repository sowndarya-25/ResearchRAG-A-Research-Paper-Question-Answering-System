import pymupdf
from pathlib import Path


PDF_PATH = Path("documents/research_paper.pdf")


def extract_text_from_pdf(pdf_path):
    pages = []

    document = pymupdf.open(pdf_path)

    for page_number, page in enumerate(document, start=1):
        text = page.get_text()

        if text.strip():
            pages.append({
                "page_number": page_number,
                "text": text
            })

    document.close()

    return pages


if __name__ == "__main__":
    extracted_pages = extract_text_from_pdf(PDF_PATH)

    print(f"Total pages extracted: {len(extracted_pages)}")

    for page in extracted_pages[:2]:
        print(f"\n--- Page {page['page_number']} ---")
        print(page["text"][:1000])