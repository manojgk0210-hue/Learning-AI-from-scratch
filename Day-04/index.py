import os
import json
import math
import time
from pypdf import PdfReader
from dotenv import load_dotenv
from google.genai import types

load_dotenv()

INDEX_FILE = "chunks.json"
EMBED_MODEL = os.getenv("EMBED_MODEL") or "gemini-embedding-001"
CHUNK_WORDS = 500
OVERLAP_WORDS = 50
BATCH_SIZE = 20


def extract_text(pdf_path):
    """Read every page of the PDF and return the plain text."""
    reader = PdfReader(pdf_path)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    if not text.strip():
        raise ValueError("No text found in this PDF. It may be a scanned image.")
    return text


def chunk_text(text, size=CHUNK_WORDS, overlap=OVERLAP_WORDS):
    """Split text into overlapping pieces of about `size` words."""
    words = text.split()
    chunks = []
    step = size - overlap
    for start in range(0, len(words), step):
        piece = words[start:start + size]
        chunks.append(" ".join(piece))
        if start + size >= len(words):
            break
    return chunks


def embed_texts(client, texts, task_type, max_retries=5):
    """Turn texts into embedding vectors, in small batches, staying under the free-tier limit."""
    vectors = []
    for i in range(0, len(texts), 10):
        batch = texts[i:i + 10]

        for attempt in range(max_retries):
            try:
                result = client.models.embed_content(
                    model=EMBED_MODEL,
                    contents=batch,
                    config=types.EmbedContentConfig(task_type=task_type),
                )
                break
            except Exception as error:
                if "429" in str(error) and attempt < max_retries - 1:
                    print("[index] Rate limit reached. Waiting 65 seconds...")
                    time.sleep(65)
                else:
                    raise

        vectors.extend(e.values for e in result.embeddings)
        print(f"[index] Embedded {min(i + 10, len(texts))}/{len(texts)} chunks")
        time.sleep(20)  # keeps the rate under 30,000 tokens per minute

    return vectors


def build_index(client, pdf_path):
    """Read the PDF, chunk it, embed each chunk, and save everything to chunks.json."""
    text = extract_text(pdf_path)
    chunks = chunk_text(text)
    print(f"[index] {len(chunks)} chunks created. Embedding...")

    vectors = embed_texts(client, chunks, task_type="RETRIEVAL_DOCUMENT")

    data = {
        "source": os.path.basename(pdf_path),
        "chunks": [
            {"id": i, "text": chunk, "vector": vector}
            for i, (chunk, vector) in enumerate(zip(chunks, vectors))
        ],
    }
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f)

    print(f"[index] Saved {len(chunks)} chunks to {INDEX_FILE}.")
    return data


def load_index():
    """Load the saved index, or return None if it doesn't exist yet."""
    if not os.path.exists(INDEX_FILE):
        return None
    with open(INDEX_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    print(f"Loaded index for '{data['source']}' with {len(data['chunks'])} chunks.")
    return data


def cosine(a, b):
    """How similar two vectors are: 1.0 means the same direction, 0 means unrelated."""
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def search(client, index, question, k=4):
    """Return the k chunks most similar to the question, with their scores."""
    question_vector = embed_texts(client, [question], task_type="RETRIEVAL_QUERY")[0]
    scored = [
        (cosine(question_vector, chunk["vector"]), chunk)
        for chunk in index["chunks"]
    ]
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:k]