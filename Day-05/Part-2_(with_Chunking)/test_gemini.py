"""
PART 1 - Test the chunks with Gemini.

Run:  python test_gemini.py

Step 1: checks that the Gemini connection works (sends a tiny test message).
Step 2: lets you ask a question. The script picks the chunks that share the
        most words with the question and sends only those to Gemini.

It reuses the chunking functions from main.py, so the chunks are the same
ones you saw in main.py. Requires a .env file with GEMINI_API_KEY in this folder.
"""
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

import re

from main import PDF_FOLDER, load_all_chunks

STOPWORDS = {
    "the", "a", "an", "is", "are", "was", "were", "of", "to", "and", "or",
    "in", "on", "at", "it", "its", "that", "this", "with", "for", "be",
    "i", "you", "he", "she", "we", "they", "what", "how", "why", "do",
    "does", "can", "about", "from", "by", "as", "if", "not",
}


def meaningful_words(text):
    """Lowercase words, without the stopwords."""
    return {w for w in re.findall(r"[a-z]+", text.lower()) if w not in STOPWORDS}

load_dotenv()

MODEL = os.getenv("MODEL") or "gemini-2.5-flash"
TOP_K = 5

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def test_connection():
    """Send a tiny message to confirm the API key and model work."""
    print(f"Testing connection to {MODEL}...")
    try:
        response = client.models.generate_content(
            model=MODEL,
            contents="Reply with the single word: connected",
            config=types.GenerateContentConfig(max_output_tokens=20),
        )
        print(f"Connection OK. Gemini replied: {response.text.strip()}")
        return True
    except Exception as error:
        print("Connection FAILED:", error)
        print("Check GEMINI_API_KEY and MODEL in your .env file.")
        return False


def pick_chunks(chunks, question, k=TOP_K):
    """Return the k chunks that share the most words with the question."""
    question_words = meaningful_words(question)
    scored = []
    for chunk in chunks:
        score = len(question_words & meaningful_words(chunk["text"]))
        scored.append((score, chunk))
    scored.sort(key=lambda item: (-item[0], item[1]["id"]))
    return scored[:k]


def ask_with_chunks(chunks, question):
    picks = pick_chunks(chunks, question)
    scores = [score for score, _ in picks]
    print(f"[picked chunks {[c['id'] for _, c in picks]} with matching-word counts {scores}]")
    if max(scores) == 0:
        print("[note: no words matched, so these chunks were picked by position]")

    excerpts = "\n\n".join(
        f"[Chunk {c['id']} from {c['source']}]\n{c['text']}" for _, c in picks
    )
    prompt = f"Excerpts from the DevOps notes:\n\n{excerpts}\n\nQuestion: {question}"

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=(
                "Answer only from the excerpts you are given. "
                "If the answer is not in them, say so."
            ),
            temperature=0.2,
            max_output_tokens=600,
        ),
    )
    tokens = response.usage_metadata.prompt_token_count if response.usage_metadata else "unknown"
    return response.text, tokens


def main():
    if not test_connection():
        return

    try:
        chunks, total_words, file_count = load_all_chunks(PDF_FOLDER)
    except Exception as error:
        print("Error loading PDFs:", error)
        return
    print(f"Loaded {file_count} PDF(s): {total_words} words -> {len(chunks)} chunks.")
    print("Type a question, or /exit to quit.")

    while True:
        question = input("\nYou: ").strip()
        if not question:
            continue
        if question.lower() == "/exit":
            break
        try:
            answer, tokens = ask_with_chunks(chunks, question)
            print(f"\nAI: {answer}")
            print(f"[tokens sent to Gemini: {tokens}]")
        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
