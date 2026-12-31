"""
PART 3 - Embeddings for ALL the DevOps PDFs, with the vectors stored in JSON.

This file handles:
  1. Reading every PDF in ../Part-0/by-topic
  2. Splitting them into chunks
  3. Turning each chunk into a vector with Gemini (embedding)
  4. Saving the chunks and vectors to vector_store.json
  5. Searching that file by meaning when you ask a question

The store is only rebuilt when the PDFs or settings change, so the
expensive embedding step runs once.
"""
import os
import json
import math
import time
from pathlib import Path

from pypdf import PdfReader
from google.genai import types

EMBED_MODEL = os.getenv("EMBED_MODEL") or "gemini-embedding-001"
PDF_FOLDER = Path("../Part-0/by-topic")
STORE_FILE = "vector_store.json"

CHUNK_WORDS = 300
OVERLAP_WORDS = 30
OUTPUT_DIM = 768        # smaller vectors = smaller JSON file, still good for search
BATCH_SIZE = 50         # chunks sent to Gemini in one request
PAUSE_SECONDS = 2       # short pause between requests to stay under rate limits
MAX_RETRIES = 5


# ---------- Reading and chunking ----------

def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def chunk_text(text, source, size=CHUNK_WORDS, overlap=OVERLAP_WORDS):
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


def read_all_chunks(folder):
    """Return (list_of_chunks, list_of_pdf_names)."""
    pdf_files = sorted(folder.glob("*.pdf"))
    if not pdf_files:
        raise FileNotFoundError(f"No PDF files found in {folder.resolve()}")

    all_chunks = []
    for pdf_file in pdf_files:
        text = extract_text(pdf_file)
        all_chunks.extend(chunk_text(text, source=pdf_file.name))
        print(f"  read {pdf_file.name}")
    for number, chunk in enumerate(all_chunks):
        chunk["id"] = number
    return all_chunks, [f.name for f in pdf_files]


# ---------- Embedding ----------

def embed(client, texts, task_type):
    """Turn texts into vectors in batches. Retries if the rate limit is hit."""
    vectors = []
    for i in range(0, len(texts), BATCH_SIZE):
        batch = texts[i:i + BATCH_SIZE]

        for attempt in range(MAX_RETRIES):
            try:
                result = client.models.embed_content(
                    model=EMBED_MODEL,
                    contents=batch,
                    config=types.EmbedContentConfig(
                        task_type=task_type,
                        output_dimensionality=OUTPUT_DIM,
                    ),
                )
                break
            except Exception as error:
                if "429" in str(error) and attempt < MAX_RETRIES - 1:
                    print("  Rate limit reached, waiting 60 seconds...")
                    time.sleep(60)
                else:
                    raise

        vectors.extend(e.values for e in result.embeddings)
        print(f"  embedded {min(i + BATCH_SIZE, len(texts))}/{len(texts)} chunks")
        time.sleep(PAUSE_SECONDS)
    return vectors


# ---------- Storing in JSON ----------

def build_store(client):
    """Read the PDFs, embed every chunk, and save everything to vector_store.json."""
    print("Reading PDFs...")
    chunks, file_names = read_all_chunks(PDF_FOLDER)
    print(f"Created {len(chunks)} chunks. Embedding them now (this takes a while the first time)...")

    # RETRIEVAL_DOCUMENT: these texts will be searched through later
    vectors = embed(client, [c["text"] for c in chunks], task_type="RETRIEVAL_DOCUMENT")
    for chunk, vector in zip(chunks, vectors):
        chunk["vector"] = vector

    store = {
        "embed_model": EMBED_MODEL,
        "output_dim": OUTPUT_DIM,
        "chunk_words": CHUNK_WORDS,
        "overlap_words": OVERLAP_WORDS,
        "files": file_names,
        "chunks": chunks,
    }
    with open(STORE_FILE, "w", encoding="utf-8") as f:
        json.dump(store, f, ensure_ascii=False)
    print(f"Saved {len(chunks)} chunks and their vectors to {STORE_FILE}.")
    return store


def load_store():
    if not Path(STORE_FILE).exists():
        return None
    with open(STORE_FILE, "r", encoding="utf-8") as f:
        store = json.load(f)
    print(f"Loaded {STORE_FILE}: {len(store['chunks'])} chunks from {len(store['files'])} PDF(s).")
    return store


def store_is_current(store):
    """The saved store is only valid if the PDFs and settings have not changed."""
    current_files = sorted(f.name for f in PDF_FOLDER.glob("*.pdf"))
    return (
        store["embed_model"] == EMBED_MODEL
        and store["output_dim"] == OUTPUT_DIM
        and store["chunk_words"] == CHUNK_WORDS
        and store["overlap_words"] == OVERLAP_WORDS
        and sorted(store["files"]) == current_files
    )


def get_store(client, rebuild=False):
    if not rebuild:
        store = load_store()
        if store and store_is_current(store):
            return store
        if store:
            print("The saved store is out of date (PDFs or settings changed). Rebuilding...")
    return build_store(client)


# ---------- Searching by meaning ----------

def cosine(a, b):
    """1.0 = same meaning, around 0 = unrelated."""
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def search(client, store, question, k=4):
    """Return the k chunks whose meaning is closest to the question."""
    # RETRIEVAL_QUERY: the text is a question we are searching with
    question_vector = embed(client, [question], task_type="RETRIEVAL_QUERY")[0]
    scored = [(cosine(question_vector, chunk["vector"]), chunk) for chunk in store["chunks"]]
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:k]
