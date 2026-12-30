"""
PART 3 - Ask questions about all the DevOps PDFs.

Run:  python main.py

The first run reads every PDF, embeds the chunks, and saves them to
vector_store.json. Later runs load that file, so they start quickly.

Commands:
  /rebuild   re-read the PDFs and rebuild the vector store
  /exit      quit
"""
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from embeddings import get_store, search

load_dotenv()

MODEL = os.getenv("MODEL") or "gemini-2.5-flash"
TOP_K = 4

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = (
    "You are a helpful DevOps tutor. First, answer using the excerpts from the user's notes. "
    "If the excerpts do not contain the answer, say 'The notes do not cover this.' "
    "Then, if you can, give a short answer from general knowledge and label it clearly as "
    "'General knowledge (not from your notes):'. Keep answers simple and use short examples."
)


def answer_question(store, question):
    hits = search(client, store, question, k=TOP_K)

    print("[most similar chunks]")
    for score, chunk in hits:
        print(f"  chunk {chunk['id']:>4}  similarity {score:.3f}  from {chunk['source']}")

    excerpts = "\n\n".join(
        f"[Chunk {chunk['id']} from {chunk['source']}]\n{chunk['text']}" for _, chunk in hits
    )
    prompt = f"Excerpts from the notes:\n\n{excerpts}\n\nQuestion: {question}"

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.3,
            max_output_tokens=800,
        ),
    )
    tokens = response.usage_metadata.prompt_token_count if response.usage_metadata else "unknown"
    return response.text, tokens


def main():
    try:
        store = get_store(client)
    except Exception as error:
        print("Error building the store:", error)
        return

    print("\nAsk a question about the DevOps notes. Commands: /rebuild | /exit")

    while True:
        question = input("\nYou: ").strip()
        if not question:
            continue
        if question.lower() == "/exit":
            break
        if question.lower() == "/rebuild":
            try:
                store = get_store(client, rebuild=True)
            except Exception as error:
                print("Error:", error)
            continue

        try:
            answer, tokens = answer_question(store, question)
            print(f"\nAI: {answer}")
            print(f"[tokens sent to Gemini: {tokens}]")
        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
