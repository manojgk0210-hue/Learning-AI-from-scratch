import os
import json
import shlex
from dotenv import load_dotenv
from google import genai
from google.genai import types

from index import build_index, load_index, search

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = os.getenv("MODEL") or "gemini-2.5-flash"
HISTORY_FILE = "chat_history.json"
MAX_MESSAGES = int(os.getenv("MAX_MESSAGES") or 20)
TOP_K = int(os.getenv("TOP_K") or 4)

SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT") or (
    "You are a friendly AI tutor. Explain things simply and use short examples. "
    "When given excerpts from a document, answer only from them. "
    "If the answer is not in the excerpts, say so."
)

settings = {
    "temperature": float(os.getenv("TEMPERATURE") or 0.7),
    "max_output_tokens": int(os.getenv("MAX_OUTPUT_TOKENS") or 1024),
}

messages = []
index = None  # loaded from chunks.json, or built with /index


# ---------- History ----------

def load_history():
    global messages
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            messages = json.load(f)
        print(f"Loaded {len(messages)} messages from {HISTORY_FILE}.")


def save_history():
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(messages, f, indent=2, ensure_ascii=False)


def trim_history():
    del messages[:-MAX_MESSAGES]
    if messages and messages[0]["role"] == "model":
        del messages[0]


# ---------- Chat ----------

def make_config():
    return types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=settings["temperature"],
        max_output_tokens=settings["max_output_tokens"],
    )


def build_prompt(question):
    """Find the relevant chunks and build the prompt. Returns (prompt, stored_text)."""
    if index is None:
        return question, question

    hits = search(client, index, question, k=TOP_K)
    chunk_ids = [chunk["id"] for _, chunk in hits]
    print(f"[retrieved] chunks {chunk_ids}")
    for score, chunk in hits:
        print(f"  chunk {chunk['id']}: similarity {score:.3f}")

    excerpts = "\n\n".join(
        f"[Excerpt {chunk['id']}]\n{chunk['text']}" for _, chunk in hits
    )
    prompt = (
        "Use these excerpts from the document to answer the question.\n\n"
        f"{excerpts}\n\nQuestion: {question}"
    )
    # Save only the question and which chunks were used, not the excerpts
    stored_text = f"{question} [sources: chunks {chunk_ids}]"
    return prompt, stored_text


def chat_with_ai(question):
    trim_history()
    prompt, stored_text = build_prompt(question)

    new_content = {"role": "user", "parts": [{"text": prompt}]}
    contents = messages + [new_content]

    print("\nAI: ", end="", flush=True)

    answer_parts = []
    usage = None

    stream = client.models.generate_content_stream(
        model=MODEL,
        contents=contents,
        config=make_config(),
    )

    for chunk in stream:
        if chunk.text:
            print(chunk.text, end="", flush=True)
            answer_parts.append(chunk.text)
        if chunk.usage_metadata:
            usage = chunk.usage_metadata

    print()

    # Save only after a successful reply
    messages.append({"role": "user", "parts": [{"text": stored_text}]})
    messages.append({"role": "model", "parts": [{"text": "".join(answer_parts)}]})
    save_history()

    return usage


def print_usage(usage):
    if usage:
        print(
            f"[tokens] input: {usage.prompt_token_count} | "
            f"reply: {usage.candidates_token_count} | "
            f"total: {usage.total_token_count}"
        )


# ---------- Main loop ----------

def main():
    global index

    load_history()
    index = load_index()

    print("\nWelcome to My First AI Chatbot!")
    print("Commands:")
    print("  /exit                       Quit")
    print("  /reset                      Clear chat history")
    print("  /temp <0.0-2.0>             Change creativity (current: {})".format(settings["temperature"]))
    print("  /index <path.pdf>           Build the search index (run once per PDF)")
    print("  <question>                  Ask (uses the index if one is loaded)")

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        command = user_input.lower()

        if command == "/exit":
            break

        if command == "/reset":
            messages.clear()
            save_history()
            print("Conversation cleared.")
            continue

        if command.startswith("/temp"):
            try:
                settings["temperature"] = float(user_input.split()[1])
                print(f"Temperature set to {settings['temperature']}")
            except (IndexError, ValueError):
                print("Usage: /temp 0.2")
            continue

        if command.startswith("/index"):
            try:
                parts = shlex.split(user_input)
                index = build_index(client, parts[1])
            except IndexError:
                print('Usage: /index "My Book.pdf"')
            except Exception as error:
                print("Error:", error)
            continue

        try:
            # Allow "/ask question" as well as a plain question
            question = user_input[4:].strip() if command.startswith("/ask") else user_input
            usage = chat_with_ai(question)
            print_usage(usage)
        except Exception as error:
            print("\nError:", error)


if __name__ == "__main__":
    main()