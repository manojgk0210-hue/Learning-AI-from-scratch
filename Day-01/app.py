
import os
from dotenv import load_dotenv
from litellm import completion

# Load environment variables from .env
load_dotenv()

# Read model configuration
MODEL = os.getenv("MODEL")

if not MODEL:
    raise ValueError("MODEL is missing in your .env file")

# Store conversation history
messages = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant. Give simple and clear answers."
    }
]


def chat_with_ai(user_input):
    """Send the user's message to the AI model."""

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:
        response = completion(
            model=MODEL,
            messages=messages,
            temperature=0.7
        )

        ai_response = response.choices[0].message.content

        messages.append({
            "role": "assistant",
            "content": ai_response
        })

        return ai_response

    except Exception as error:
        # Remove the unanswered user message from history
        messages.pop()
        return f"Error: {error}"


def main():
    print("\n================================")
    print("       MY FIRST AI CHATBOT")
    print("================================")
    print(f"Model: {MODEL}")
    print("Type /reset to clear chat history.")
    print("Type /exit to close the chatbot.")
    print("--------------------------------")

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "/exit":
            print("\nAI: Goodbye!")
            break

        if user_input.lower() == "/reset":
            messages.clear()
            messages.append({
                "role": "system",
                "content": "You are a helpful AI assistant. Give simple and clear answers."
            })
            print("\nAI: Conversation history cleared.")
            continue

        print("\nAI: ", end="", flush=True)

        answer = chat_with_ai(user_input)
        print(answer)


if __name__ == "__main__":
    main()
