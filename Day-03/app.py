import os
import json
import shlex
import mimetypes
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = os.getenv("MODEL") or "gemini-2.5-flash"
HISTORY_FILE = "chat_history.json"
MAX_MESSAGES = int(os.getenv("MAX_MESSAGES") or 20)

SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT") or (
    "You are a friendly AI tutor. Explain things simply and use short examples. "
    "When given a document, answer from it and say so if the answer is not in it."
)

settings = {
    "temperature": float(os.getenv("TEMPERATURE") or 0.7),
    "max_output_tokens": int(os.getenv("MAX_OUTPUT_TOKENS") or 1024),
}

TEXT_EXTS = {".txt", ".md", ".csv", ".py", ".json"}
PDF_EXTS = {".pdf"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}

messages = []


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


# ---------- Files ----------

def build_file_content(path, question):
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")

    ext = p.suffix.lower()

    if ext in TEXT_EXTS:
        text = p.read_text(encoding="utf-8")
        estimated_tokens = len(text) // 4  # rough rule: 1 token is about 4 characters
        print(f"[file] {p.name}: {len(text)} characters (about {estimated_tokens} tokens)")
        prompt = f"Document: {p.name}\n\n{text}\n\nQuestion: {question}"
        parts = [types.Part.from_text(text=prompt)]

    elif ext in PDF_EXTS | IMAGE_EXTS:
        mime_type = mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        data = p.read_bytes()
        print(f"[file] {p.name}: {len(data)} bytes as {mime_type}")
        parts = [
            types.Part.from_bytes(data=data, mime_type=mime_type),
            types.Part.from_text(text=question),
        ]

    else:
        raise ValueError(f"Unsupported file type: {ext}")

    content = types.Content(role="user", parts=parts)
    # Only the question is saved to history, not the file contents
    stored_text = f"[file: {p.name}] {question}"
    return content, stored_text


# ---------- Chat ----------

def make_config():
    return types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=settings["temperature"],
        max_output_tokens=settings["max_output_tokens"],
    )


def chat_with_ai(question, file_path=None):
    trim_history()
    history = list(messages)

    if file_path:
        new_content, stored_text = build_file_content(file_path, question)
    else:
        new_content = types.Content(role="user", parts=[types.Part.from_text(text=question)])
        stored_text = question

    print("\nAI: ", end="", flush=True)

    answer_parts = []
    usage = None

    stream = client.models.generate_content_stream(
        model=MODEL,
        contents=history + [new_content],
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
    answer = "".join(answer_parts)
    messages.append({"role": "user", "parts": [{"text": stored_text}]})
    messages.append({"role": "model", "parts": [{"text": answer}]})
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

def parse_file_command(user_input):
    parts = shlex.split(user_input)
    path = parts[1]
    question = " ".join(parts[2:]) or "Summarize this file."
    return path, question


def main():
    load_history()

    print("\nWelcome to My First AI Chatbot!")
    print("Commands:")
    print("  /exit                      Quit")
    print("  /reset                     Clear history")
    print("  /temp <0.0-2.0>            Change creativity (current: {})".format(settings["temperature"]))
    print("  /file <path> <question>    Ask about a .txt, .md, or .pdf file")
    print("  /image <path> <question>   Ask about an image")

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

        try:
            if command.startswith("/file") or command.startswith("/image"):
                path, question = parse_file_command(user_input)
                usage = chat_with_ai(question, file_path=path)
            else:
                usage = chat_with_ai(user_input)

            print_usage(usage)

        except Exception as error:
            print("\nError:", error)


if __name__ == "__main__":
    main()