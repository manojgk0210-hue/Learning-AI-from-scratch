import json
from pathlib import Path

import ollama
import numpy as np

EMBED_FILE = Path("embeddings.json")
EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama3.2:3b"
TOP_K = 3


def load_records():
    return json.loads(EMBED_FILE.read_text(encoding="utf-8"))


def cosine_similarity(a, b):
    a = np.array(a)
    b = np.array(b)
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))


def find_relevant_chunks(question, records):
    q_vec = ollama.embed(model=EMBED_MODEL, input=question)["embeddings"][0]
    scored = [
        (cosine_similarity(q_vec, r["embedding"]), r)
        for r in records
    ]
    scored.sort(key=lambda x: x[0], reverse=True)
    return [r for _, r in scored[:TOP_K]]


def answer(question, records):
    chunks = find_relevant_chunks(question, records)

    context = "\n\n".join(
        f"[{c['source']}, chunk {c['chunk_id']}]\n{c['text']}" for c in chunks
    )

    prompt = (
        "Answer the question using only the context below. "
        "If the answer is not in the context, say you don't know.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}"
    )

    response = ollama.chat(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"], chunks


def main():
    records = load_records()
    print(f"Loaded {len(records)} chunks. Ask a question (type 'quit' to exit).\n")

    while True:
        question = input("You: ").strip()
        if question.lower() in ("quit", "exit"):
            break
        if not question:
            continue

        reply, sources = answer(question, records)
        print(f"\nBot: {reply}")
        print("Sources:", ", ".join(f"{c['source']} (chunk {c['chunk_id']})" for c in sources))
        print()


if __name__ == "__main__":
    main()