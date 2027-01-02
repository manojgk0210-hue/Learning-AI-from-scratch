# import ollama

# response = ollama.chat(
#     model="llama3.2:3b",
#     messages=[
#         {"role": "user", "content": "Explain what an LLM is in two sentences."}
#     ],
# )

# print(response["message"]["content"])

import ollama

history = []

while True:
    user_input = input("You: ")
    if user_input.lower() in ("quit", "exit"):
        break
    history.append({"role": "user", "content": user_input})
    response = ollama.chat(model="llama3.2:3b", messages=history)
    reply = response["message"]["content"]
    history.append({"role": "assistant", "content": reply})
    print("Bot:", reply)