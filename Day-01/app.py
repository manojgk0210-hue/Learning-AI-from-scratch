import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = os.getenv("MODEL") or "gemini-2.5-flash"

messages = []


def chat_with_ai(user_input):
    messages.append({
        "role": "user",
        "parts": [{"text": user_input}]
    })

    response = client.models.generate_content(
        model=MODEL,
        contents=messages
    )

    answer = response.text

    messages.append({
        "role": "model",
        "parts": [{"text": answer}]
    })

    return answer


def main():
    print("Welcome to My First AI Chatbot!")
    print("Type /exit to quit.")
    print("Type /reset to clear history.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == "/exit":
            break

        if user_input.lower() == "/reset":
            messages.clear()
            print("Conversation cleared.")
            continue

        if not user_input:
            continue

        try:
            answer = chat_with_ai(user_input)
            print("\nAI:", answer)

        except Exception as error:
            messages.pop()
            print("Error:", error)


if __name__ == "__main__":
<<<<<<< HEAD
    main()
=======
    main()
>>>>>>> 61574b47ab01ac1dcf969d907aad45470c400c11
