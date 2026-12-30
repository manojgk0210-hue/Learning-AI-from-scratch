"""
PART 0 - Send the WHOLE PDF(s) with every question (no chunking, no embeddings).

Run:  python main.py

1. Type the path of ONE PDF, or the path of a FOLDER (every PDF in it is used).
   You can drag a file or folder into the terminal.
2. Type your question. The whole PDF(s) are sent to Gemini every time.
3. Type /file to choose another PDF or folder, or /exit to quit.

Each answer shows how many input tokens were sent, so you can compare this
with Part 1 and Part 2.
"""
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = os.getenv("MODEL") or "gemini-2.5-flash"
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

SYSTEM_PROMPT = (
    "You are a friendly AI tutor. Explain things simply and use short examples. "
    "Answer from the PDF documents you are given. If the answer is not in them, say so."
)


def load_pdfs(path):
    """Return a list of (file_name, bytes) for one PDF or for every PDF in a folder."""
    p = Path(path.strip().strip('"'))  # drag-and-drop adds quotes on Windows
    if not p.exists():
        raise FileNotFoundError(f"Not found: {p}")

    if p.is_dir():
        files = sorted(f for f in p.iterdir() if f.suffix.lower() == ".pdf")
        if not files:
            raise ValueError("No .pdf files in that folder.")
    elif p.suffix.lower() == ".pdf":
        files = [p]
    else:
        raise ValueError("Please give a .pdf file or a folder that contains PDFs.")

    docs = [(f.name, f.read_bytes()) for f in files]
    total_kb = sum(len(data) for _, data in docs) / 1024
    print(f"[loaded] {len(docs)} PDF(s), {total_kb:,.0f} KB total, sent with every question:")
    for name, data in docs:
        print(f"   - {name} ({len(data) / 1024:,.0f} KB)")
    return docs


def ask(docs, question):
    """Send all the PDFs plus the question. Return the answer and the usage numbers."""
    parts = [types.Part.from_bytes(data=data, mime_type="application/pdf") for _, data in docs]
    names = ", ".join(name for name, _ in docs)
    parts.append(types.Part.from_text(text=f"Documents: {names}\n\nQuestion: {question}"))

    response = client.models.generate_content(
        model=MODEL,
        contents=parts,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            temperature=0.5,
            max_output_tokens=1024,
        ),
    )
    return response.text, response.usage_metadata


def print_usage(usage):
    if usage:
        print(
            f"[tokens] input: {usage.prompt_token_count} | "
            f"reply: {usage.candidates_token_count} | "
            f"total: {usage.total_token_count}"
        )


def main():
    print("Welcome to Part 0: the whole PDF(s) are sent every time.")
    print("Commands: /file (choose another PDF or folder)  |  /exit")

    docs = None
    while docs is None:
        try:
            docs = load_pdfs(input("\nPDF or folder path: "))
        except Exception as error:
            print("Error:", error)

    while True:
        user_input = input("\nYou: ").strip()
        if not user_input:
            continue
        if user_input.lower() == "/exit":
            break
        if user_input.lower() == "/file":
            try:
                docs = load_pdfs(input("New PDF or folder path: "))
            except Exception as error:
                print("Error:", error)
            continue

        try:
            print("\nAI: ", end="", flush=True)
            text, usage = ask(docs, user_input)
            print(text)
            print_usage(usage)
        except Exception as error:
            print("\nError:", error)


if __name__ == "__main__":
    main()
