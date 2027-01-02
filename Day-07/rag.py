import json
from pathlib import Path

import ollama
from pypdf import PdfReader

PDF_DIR = Path("by-topic")
OUT_FILE = Path("embeddings.json")
EMBED_MODEL = "nomic-embed-text"
CHUNK_SIZE = 800     # characters per chunk
OVERLAP = 100        # characters shared between neighboring chunks


def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)


def chunk_text(text):
    text = " ".join(text.split())  # collapse extra whitespace and newlines
    chunks = []
    start = 0
    while start < len(text):
        end = start + CHUNK_SIZE
        chunks.append(text[start:end])
        start = end - OVERLAP
    return chunks


def main():
    records = []

    for pdf_path in sorted(PDF_DIR.glob("*.pdf")):
        print(f"Reading {pdf_path.name}...")
        text = extract_text(pdf_path)

        if not text.strip():
            print("  No text found (it may be a scanned PDF). Skipping.")
            continue

        chunks = chunk_text(text)
        print(f"  {len(chunks)} chunks")

        for i, chunk in enumerate(chunks):
            result = ollama.embed(model=EMBED_MODEL, input=chunk)
            records.append({
                "source": pdf_path.name,
                "chunk_id": i,
                "text": chunk,
                "embedding": result["embeddings"][0],
            })

    OUT_FILE.write_text(json.dumps(records), encoding="utf-8")
    print(f"Saved {len(records)} chunks to {OUT_FILE}")


if __name__ == "__main__":
    main()