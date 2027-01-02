# Day 02: Python AI Chatbot with Streaming, System Prompts, Chat History and Image Input (Gemini API)

**Learn AI from scratch in Python:** Day 02 of the free **Learning AI from Scratch** series. Build a smarter Gemini chatbot with streaming responses, system prompts, saved chat history (JSON), temperature control, token counting and multimodal image input.

**Topics covered:** streaming LLM responses, system prompt, temperature, max tokens, chat history JSON, multimodal AI, Gemini image understanding, token usage.

**Series:** [Learning AI from Scratch](../README.md) | **Previous:** [Day 01](../Day-01/README.md) | **Next:** [Day 03: Chat with a PDF](../Day-03/README.md)

Welcome to Day 02. In Day 01 we built a simple chatbot that could reply to text. In Day 02 we upgrade it: answers now stream word by word, the bot has a personality through a system prompt, the conversation is saved to a file, old messages are trimmed, and the bot can look at images. We also track how many tokens each turn uses.

## What You'll Learn

- How streaming makes answers appear word by word
- What a system prompt is, and how it shapes the AI's behavior
- How user and model (AI) messages make up a conversation
- How to save chat history to a JSON file and load it on startup
- How to limit history so long chats don't run out of context
- How to send an image along with a text question (multimodal input)
- How to change settings such as temperature and output length
- How to read token usage from each reply

## Prerequisites

- Completed Day 01 (virtual environment, `.env` file, and Gemini API key)
- Python 3.13
- A Gemini API key from [Google AI Studio](https://aistudio.google.com/)

## Project Structure

```
Day-02/
├── venv/                  # Virtual environment
├── image/
│   └── screenshot.png     # Image you want to ask about
├── app.py                 # Chatbot application
├── chat_history.json      # Created automatically to store conversations
├── requirements.txt
└── README.md
```

## Setup

### 1. Activate your virtual environment

```bash
source venv/Scripts/activate
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install google-genai python-dotenv
```

### 3. Configure the `.env` file

Create a `.env` file in the `Day-02` folder:

```dotenv
MODEL=gemini-2.5-flash
GEMINI_API_KEY=your_api_key_here

# Optional settings
TEMPERATURE=0.7
MAX_OUTPUT_TOKENS=1024
MAX_MESSAGES=20
SYSTEM_PROMPT=You are a friendly AI tutor. Explain things simply and use short examples.
```

| Variable            | What it does                                                        |
| ------------------- | ------------------------------------------------------------------- |
| `MODEL`             | Which Gemini model to use                                           |
| `GEMINI_API_KEY`    | Your private API key. Never share or commit it.                     |
| `TEMPERATURE`       | Creativity level, from 0.0 (consistent) to 2.0 (more varied)        |
| `MAX_OUTPUT_TOKENS` | Maximum length of one reply                                         |
| `MAX_MESSAGES`      | How many past messages are sent to the AI each turn                 |
| `SYSTEM_PROMPT`     | The role or personality the AI should follow                        |

Add these to `.gitignore` so private data stays off GitHub:

```gitignore
.env
venv/
chat_history.json
```

## Running the Chatbot

```bash
python app.py
```

### Commands

| Command                       | Action                                   |
| ----------------------------- | ---------------------------------------- |
| `/exit`                       | Quit the chatbot                         |
| `/reset`                      | Clear the conversation                   |
| `/temp <0.0-2.0>`             | Change creativity while the app runs     |
| `/image <path> <question>`    | Ask a question about an image            |

### Example: asking about an image

```
You: /image image/screenshot.png describe what this image shows
AI: The image shows a terminal window running a Python chatbot...
[tokens] input: 1250 | reply: 80 | total: 1330
```

Use quotes around the path if it contains spaces:

```
/image image/screenshot.png describe what this image shows
```

## Key Concepts

### Streaming

Normally the AI writes its whole answer and then sends it. With streaming, the answer arrives in small pieces and the app prints each piece right away. That's why you see the text appear word by word, like ChatGPT. The code uses `generate_content_stream()` and prints each `chunk.text` as it comes in.

### System Prompt vs. User vs. Model

A conversation has three roles:

- **System prompt:** Instructions for the AI about how to behave. It's like a job description. For example, "You are a friendly AI tutor" makes the bot explain things simply. The user never types this, and it stays the same for every turn.
- **User:** You. Each message you type is a `user` message.
- **Model (the AI):** The reply the AI sends back. Gemini calls this role `model`, not `assistant`.

To try it, change `SYSTEM_PROMPT` in `.env` to "You are a strict Python code reviewer" and ask the same question. The answers will change.

### Saving History

After every reply, the conversation is written to `chat_history.json`. When you restart the app, it loads that file, so you can continue where you left off. `/reset` clears both memory and the file.

### Trimming History

Every turn, the whole conversation is sent back to the AI. Long chats make that expensive and can run out of room in the context window. `MAX_MESSAGES` keeps only the most recent messages. Each exchange is two messages (one user, one model), so `MAX_MESSAGES=20` means about 10 exchanges. Older messages stay in the file but are not sent to the AI.

### Multimodal Input (Images)

Gemini can read images as well as text. When you use `/image`, the app reads the file, sends the image bytes together with your question, and the AI answers based on what it sees. Only the text is saved to the history file. Images are not stored in it.

### Temperature

Temperature controls how random the answers are:

- **Low (0.0 to 0.3):** Focused and repeatable. Good for facts and code.
- **Medium (around 0.7):** Balanced. The default.
- **High (1.0 to 2.0):** More varied and creative, but less predictable.

Try `/temp 0`, ask the same question twice, then try `/temp 1.5` and compare.

### Tokens

Tokens are small pieces of text, roughly 4 characters each. After every reply you'll see:

```
[tokens] input: 261 | reply: 55 | total: 316
```

- **input:** Everything sent to the AI (history plus your new message)
- **reply:** The AI's answer
- **total:** input + reply

The input number grows each turn because the history is resent every time.

### Max Output Tokens

`MAX_OUTPUT_TOKENS` is the limit for one reply, not for the whole chat. If a reply reaches the limit, it gets cut off.

## Troubleshooting

| Problem                                | Cause and Fix                                                                 |
| -------------------------------------- | ----------------------------------------------------------------------------- |
| `FileNotFoundError` on `/image`        | The path is wrong. Check the folder with `ls image/` and use the exact name.  |
| `pop from empty list`                  | The old `messages.pop()` is still in `main()`. Remove it from the `except` block. |
| Image path fails with spaces           | Wrap the path in quotes, for example `"image/my file.png"`.                   |
| `404 Not Found`                        | Model name is wrong. Use `MODEL=gemini-2.5-flash` with no `gemini/` prefix.   |
| `401` or `403`                         | API key is missing, wrong, or revoked.                                        |
| Answers don't change with the system prompt | Restart the app after editing `.env`.                                    |

## What's Next

Day 03 will cover [coming soon].

---

Part of the **Learning AI from Scratch** series.
