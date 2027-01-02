import json
from pathlib import Path

import numpy as np
import ollama
import streamlit as st

EMBED_FILE = Path("embeddings.json")
EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "llama3.2:3b"
TOP_K = 3


@st.cache_data
def load_records():
    return json.loads(EMBED_FILE.read_text(encoding="utf-8"))


def find_relevant_chunks(question, records):
    q = np.array(ollama.embed(model=EMBED_MODEL, input=question)["embeddings"][0])
    scored = []
    for r in records:
        v = np.array(r["embedding"])
        score = float(np.dot(q, v) / (np.linalg.norm(q) * np.linalg.norm(v)))
        scored.append((score, r))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [r for _, r in scored[:TOP_K]]


def answer(question, records):
    chunks = find_relevant_chunks(question, records)
    context = "\n\n".join(
        f"[{c['source']}, chunk {c['chunk_id']}]\n{c['text']}" for c in chunks
    )
    prompt = (
        "Answer the question using only the context below. "
        "k8s and k8's mean Kubernetes. "
        "If the answer is not in the context, say you don't know.\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {question}"
    )
    response = ollama.chat(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
    )
    return response["message"]["content"], chunks


st.title("Ask your AI notes")

records = load_records()
st.caption(f"{len(records)} chunks loaded")

question = st.text_input("Ask a question about your PDFs:")

if question:
    with st.spinner("Thinking..."):
        reply, sources = answer(question, records)
    st.write(reply)
    with st.expander("Sources"):
        for c in sources:
            st.markdown(f"**{c['source']}** (chunk {c['chunk_id']})")
            st.text(" ".join(c["text"].split())[:300] + "...")