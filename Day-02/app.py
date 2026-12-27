import os
import json
import shlex
import mimetypes
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODEL = os.getenv("MODEL") or "gemini-2.5-flash"
HISTORY_FILE = "chat_history.json"
MAX_MESSAGES = int(os.getenv("MAX_MESSAGES") or 20)

SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT") or (
    "You are a friendly AI tutor. Explain things simply and use short examples."
)

settings = {
    "temperature": float(os.getenv("TEMPERATURE") or 0.7),
    "max_output_tokens": int(os.getenv("MAX_OUTPUT_TOKENS") or 1024),
}

messages = []


# ---------- History (save, load, trim) ----------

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
    # Keep only the most recent messages
    del messages[:-MAX_MESSAGES]
    # Make sure the history starts with a user message
    if messages and messages[0]["role"] == "model":
        del messages[0]


# ---------- Chat ----------

def make_config():
    return types.GenerateContentConfig(
        system_instruction=SYSTEM_PROMPT,
        temperature=settings["temperature"],
        max_output_tokens=settings["max_output_tokens"],
    )

def chat_with_ai(user_input, image_path=None):
    trim_history()
    history = list(messages)

    if image_path:
        with open(image_path, "rb") as f:
            image_bytes = f.read()
        mime_type = mimetypes.guess_type(image_path)[0] or "image/jpeg"

        new_content = types.Content(
            role="user",
            parts=[
                types.Part.from_bytes(data=image_bytes, mime_type=mime_type),
                types.Part.from_text(text=user_input),
            ],
        )
        stored_text = f"[image: {os.path.basename(image_path)}] {user_input}"
    else:
        new_content = {"role": "user", "parts": [{"text": user_input}]}
        stored_text = user_input

    messages.append({"role": "user", "parts": [{"text": stored_text}]})

    try:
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

    except Exception:
        messages.pop()  # remove the user message, since no reply came back
        raise

    answer = "".join(answer_parts)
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

def main():
    load_history()

    print("\nWelcome to My First AI Chatbot!")
    print("Commands:")
    print("  /exit                     Quit")
    print("  /reset                    Clear history")
    print("  /temp <0.0-2.0>           Change creativity (current: {})".format(settings["temperature"]))
    print("  /image <path> <question>  Ask about an image")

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

        image_path = None
        if command.startswith("/image"):
            try:
                parts = shlex.split(user_input)
                image_path = parts[1]
                user_input = " ".join(parts[2:]) or "Describe this image."
            except (IndexError, ValueError):
                print("Usage: /image path/to/file.png your question")
                continue

        try:
            usage = chat_with_ai(user_input, image_path)
            print_usage(usage)

        except Exception as error:
            print("\nError:", error)


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("\nError:", error)