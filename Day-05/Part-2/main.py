"""
PART 2 - Embeddings: send only the chunks that match the MEANING of the question.

Run:  python main.py

Commands:
  /full   -> send the WHOLE PDF with the question (for comparison)
  /index  -> rebuild the index (only needed if the PDF changes)
  /exit   -> quit
"""
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from embeddings import build_index, load_index, search, extract_text

load_dotenv()

PDF_PATH = "Don_t Believe Everything You Think.pdf"
MODEL = os.getenv("MODEL") or "gemini-2.5-flash"
TOP_K = 3

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_gemini(prompt):
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=(
                "Answer only from the text you are given. "
                "If the answer is not in the text, say so."
            ),
            temperature=0.2,
            max_output_tokens=600,
        ),
    )
    tokens = response.usage_metadata.prompt_token_count if response.usage_metadata else "unknown"
    return response.text, tokens


def get_index(force_rebuild=False):
    index = None if force_rebuild else load_index()
    if index is None:
        index = build_index(client, PDF_PATH)
    return index


def main():
    index = get_index()
    full_text = extract_text(PDF_PATH)

    print("\nCommands: /full  |  /index  |  /exit")

    while True:
        question = input("\nYou: ").strip()
        if not question:
            continue
        if question.lower() == "/exit":
            break
        if question.lower() == "/index":
            index = get_index(force_rebuild=True)
            continue

        try:
            if question.lower() == "/full":
                # Ask a question with the whole PDF, for comparison
                question = input("Question for the whole PDF: ").strip()
                prompt = f"Document:\n{full_text}\n\nQuestion: {question}"
                mode = "whole PDF"
            else:
                hits = search(client, index, question, k=TOP_K)
                print("[most similar chunks]")
                for score, chunk in hits:
                    print(f"  chunk {chunk['id']}  similarity {score:.3f}")

                excerpts = "\n\n".join(
                    f"[Chunk {chunk['id']}]\n{chunk['text']}" for _, chunk in hits
                )
                prompt = f"Excerpts from the document:\n\n{excerpts}\n\nQuestion: {question}"
                mode = f"{TOP_K} chunks"

            answer, tokens = ask_gemini(prompt)
            print(f"\nAI: {answer}")
            print(f"[sent {mode} | input tokens: {tokens}]")
        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
