"""
PART 1 - Chunking only.

Run:  python main.py

This part does NOT call Gemini. It shows how the DevOps PDFs in by-topic/
are split into chunks, so you can see the pieces before anything is sent anywhere.

Commands:
  /stats       how many words, chunks, and how much overlap
  /list        the first few words of every chunk
  /show N      print the full text of chunk N
  /save        write all chunks to chunks.json
  /exit        quit
"""
import json
from pathlib import Path

from pypdf import PdfReader

PDF_FOLDER = Path("../Part-0/by-topic")   # every PDF in this folder is chunked (by-topic lives in Part-0)

CHUNK_WORDS = 150      # words in each chunk
OVERLAP_WORDS = 20     # words shared between neighbouring chunks
PREVIEW_WORDS = 12     # words to show per chunk in /list
OUTPUT_FILE = "chunks.json"


def extract_text(pdf_path):
    """Return all the text in the PDF as one string."""
    reader = PdfReader(pdf_path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def chunk_text(text, source, size=CHUNK_WORDS, overlap=OVERLAP_WORDS):
    """Cut the text into pieces of `size` words. Neighbours share `overlap` words."""
    if overlap >= size:
        raise ValueError("Overlap must be smaller than chunk size.")
    words = text.split()
    chunks = []
    step = size - overlap
    for start in range(0, len(words), step):
        chunks.append({
            "source": source,
            "start_word": start,
            "text": " ".join(words[start:start + size]),
        })
        if start + size >= len(words):
            break
    return chunks


def load_all_chunks(folder):
    """Read every PDF in the folder and chunk it. Each chunk gets an id across all files."""
    pdf_files = sorted(folder.glob("*.pdf"))
    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in {folder.resolve()}")

    all_chunks = []
    total_words = 0
    for pdf_file in pdf_files:
        text = extract_text(pdf_file)
        total_words += len(text.split())
        for chunk in chunk_text(text, source=pdf_file.name):
            chunk["id"] = len(all_chunks)
            all_chunks.append(chunk)
        print(f"  {pdf_file.name}: {len(text.split())} words")
    return all_chunks, total_words, len(pdf_files)


def main():
    try:
        chunks, total_words, file_count = load_all_chunks(PDF_FOLDER)
    except Exception as error:
        print("Error:", error)
        return

    print(f"Loaded {file_count} PDF(s): {total_words} words -> {len(chunks)} chunks.")
    print("Commands: /stats | /list | /show N | /save | /exit")

    while True:
        command = input("\nchunks> ").strip()
        if not command:
            continue
        if command.lower() == "/exit":
            break

        if command.lower() == "/stats":
            print(f"PDF files:         {file_count}")
            print(f"Words in total:    {total_words}")
            print(f"Chunk size:        {CHUNK_WORDS} words")
            print(f"Overlap:           {OVERLAP_WORDS} words")
            print(f"Chunks created:    {len(chunks)}")

        elif command.lower() == "/list":
            for chunk in chunks:
                preview = " ".join(chunk["text"].split()[:PREVIEW_WORDS])
                print(f"[{chunk['id']:>4}] {chunk['source']} @ word {chunk['start_word']:>6}: {preview} ...")

        elif command.lower().startswith("/show"):
            try:
                n = int(command.split()[1])
                chunk = chunks[n]
                print(f"--- chunk {n} from {chunk['source']} (starts at word {chunk['start_word']}) ---")
                print(chunk["text"])
            except (IndexError, ValueError):
                print(f"Usage: /show 0 to /show {len(chunks) - 1}")

        elif command.lower() == "/save":
            with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
                json.dump(chunks, f, indent=2, ensure_ascii=False)
            print(f"Saved {len(chunks)} chunks to {OUTPUT_FILE}")

        else:
            print("Unknown command. Use /stats, /list, /show N, /save or /exit.")


if __name__ == "__main__":
    main()
