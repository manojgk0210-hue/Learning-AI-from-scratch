"""
PART 2 - Embeddings: search by MEANING, not by shared words.

Each chunk is turned into a list of numbers (a vector) that represents its meaning.
A question is turned into a vector too. The chunks whose vectors point in the
most similar direction to the question's vector are the ones sent to Gemini.

This file builds and searches that index. Results are saved to chunks.json,
so the PDF is only embedded once.
"""
import os
import json
import math
import time

from pypdf import PdfReader
from google.genai import types

EMBED_MODEL = os.getenv("EMBED_MODEL") or "gemini-embedding-001"
INDEX_FILE = "chunks.json"

CHUNK_WORDS = 300
OVERLAP_WORDS = 30
BATCH_SIZE = 10
PAUSE_SECONDS = 20      # free tier allows a limited number of tokens per minute
MAX_RETRIES = 5


def extract_text(pdf_path):
    reader = PdfReader(pdf_path)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    if not text.strip():
        raise ValueError("No text found in this PDF. It may be a scanned image.")
    return text


def chunk_text(text, size=CHUNK_WORDS, overlap=OVERLAP_WORDS):
    words = text.split()
    chunks = []
    step = size - overlap
    for start in range(0, len(words), step):
        chunks.append(" ".join(words[start:start + size]))
        if start + size >= len(words):
            break
    return chunks


def embed(client, texts, task_type):
    """Turn a list of texts into a list of vectors, in small batches with retries."""
    vectors = []
    for i in range(0, len(texts), BATCH_SIZE):
        batch = texts[i:i + BATCH_SIZE]

        for attempt in range(MAX_RETRIES):
            try:
                result = client.models.embed_content(
                    model=EMBED_MODEL,
                    contents=batch,
                    config=types.EmbedContentConfig(task_type=task_type),
                )
                break
            except Exception as error:
                if "429" in str(error) and attempt < MAX_RETRIES - 1:
                    print("  Rate limit reached. Waiting 65 seconds...")
                    time.sleep(65)
                else:
                    raise

        vectors.extend(e.values for e in result.embeddings)
        print(f"  embedded {min(i + BATCH_SIZE, len(texts))}/{len(texts)} chunks")

        if i + BATCH_SIZE < len(texts):
            time.sleep(PAUSE_SECONDS)
    return vectors


def build_index(client, pdf_path):
    """Read, chunk, embed every chunk, and save to chunks.json."""
    text = extract_text(pdf_path)
    chunks = chunk_text(text)
    print(f"Created {len(chunks)} chunks. Embedding them now...")

    # RETRIEVAL_DOCUMENT: the text is something we will search through later
    vectors = embed(client, chunks, task_type="RETRIEVAL_DOCUMENT")

    data = {
        "source": os.path.basename(pdf_path),
        "chunks": [
            {"id": i, "text": chunk, "vector": vector}
            for i, (chunk, vector) in enumerate(zip(chunks, vectors))
        ],
    }
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)
    print(f"Saved {len(chunks)} chunks with their vectors to {INDEX_FILE}.")
    return data


def load_index():
    if not os.path.exists(INDEX_FILE):
        return None
    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    print(f"Loaded saved index for '{data['source']}' ({len(data['chunks'])} chunks).")
    return data


def cosine(a, b):
    """1.0 = same meaning/direction, 0 = unrelated."""
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def search(client, index, question, k=3):
    """Return the k chunks whose meaning is closest to the question."""
    # RETRIEVAL_QUERY: the text is a question we are searching with
    question_vector = embed(client, [question], task_type="RETRIEVAL_QUERY")[0]
    scored = [
        (cosine(question_vector, chunk["vector"]), chunk)
        for chunk in index["chunks"]
    ]
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:k]
