# Day 01: Build Your First AI Chatbot with Python and the Gemini API (Free)

**Learn AI from scratch in Python:** Day 01 of the free **Learning AI from Scratch** series. In this beginner tutorial you connect to Google's free Gemini API, send your first request to a Large Language Model (LLM), read the response, and build a simple terminal chatbot in Python that remembers the conversation.

**Topics covered:** Python chatbot, Gemini API tutorial, AI API key, `.env` file, Python virtual environment, LLM basics, chat history, Google AI Studio, beginner AI project.

**Series:** [Learning AI from Scratch](../README.md) | **Previous:** none | **Next:** [Day 02: Streaming, System Prompts and Images](../Day-02/README.md)

## What You'll Learn

- How to create and activate a Python virtual environment
- How to store API keys and settings in a `.env` file
- How to send requests to an AI model with the Gemini API
- How to test raw API requests and responses in Postman
- How to keep chat history so the AI remembers earlier messages

## Prerequisites

- Python 3.13 installed
- A free Gemini API key from [Google AI Studio](https://aistudio.google.com/)
- Git Bash or another terminal (these instructions use Git Bash on Windows)
- Postman (optional, for API testing)
## Screenshot
![Chatbot running in the terminal](https://github.com/manojgk0210-hue/Learning-AI-from-scratch/raw/main/Day-01/Build%20Your%20First%20AI%20Chat%20with%20API.png)

## Project Structure

```
Day-01/
├── venv/          # Virtual environment (created in step 1)
├── .env           # Your secret keys and settings (never commit this)
├── app.py         # Chatbot application
└── README.md
```

## Setup

### 1. Create a virtual environment

```bash
py -3.13 -m venv venv
```

### 2. Activate the virtual environment

```bash
source venv/Scripts/activate
```

You should see `(venv)` at the start of your terminal prompt.

### 3. Upgrade pip and install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install google-genai python-dotenv
```

### 4. Create the `.env` file

Create a file named `.env` in the `Day-01` folder and add the following:

```dotenv
MODEL=gemini-2.5-flash
GEMINI_API_KEY=your_api_key_here
```

| Variable         | Description                                                                 |
| ---------------- | --------------------------------------------------------------------------- |
| `MODEL`          | The Gemini model to use. For this project, use `gemini-2.5-flash`.           |
| `GEMINI_API_KEY` | Your API key from Google AI Studio. Keep it private.                        |

> **Important:** Add `.env` to your `.gitignore` so your key never gets pushed to GitHub.

```gitignore
.env
venv/
```

## Running the Chatbot

```bash
python app.py
```

Example session:

```
Welcome to My First AI Chatbot!
Type /exit to quit.
Type /reset to clear history.

You: hi
AI: Hello! How can I help you today?

You: /reset
Conversation cleared.

You: /exit
```

| Command  | Action                              |
| -------- | ----------------------------------- |
| `/exit`  | Quit the chatbot                    |
| `/reset` | Clear the conversation history      |

## Testing the API with Postman

You can send the same request the chatbot sends, and inspect the raw response.

**Method:** `POST`

**URL:**
```
https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent
```

**Headers:**

| Key              | Value                  |
| ---------------- | ---------------------- |
| `Content-Type`   | `application/json`     |
| `x-goog-api-key` | your Gemini API key    |

**Body** (select `raw` → `JSON`):

```json
{
  "contents": [
    {
      "role": "user",
      "parts": [
        { "text": "Say hello in one sentence." }
      ]
    }
  ]
}
```

A successful response returns `200 OK`. The reply text is at `candidates[0].content.parts[0].text`, and token usage is in `usageMetadata`.

## Troubleshooting

| Error                | Cause and Fix                                                                 |
| -------------------- | ----------------------------------------------------------------------------- |
| `404 Not Found`      | Wrong model name. Use `MODEL=gemini-2.5-flash` with no `gemini/` prefix.       |
| `401` or `403`       | API key is missing, incorrect, or revoked. Create a new key in AI Studio.      |
| `400 Bad Request`    | Malformed JSON, or an invalid role. Use `user` and `model`, not `assistant`.   |
| `ModuleNotFoundError`| Dependencies not installed. Activate the venv and run the install command.     |
| `(venv)` not showing | The venv isn't active. Run `source venv/Scripts/activate` again.              |

## Key Concepts

- **Tokens:** Small chunks of text (roughly 4 characters each) that the model reads and writes.
- **Context window:** The total number of tokens the model can handle in one request, including your full chat history. Gemini 2.5 Flash supports 1,048,576 tokens.
- **Max output:** The default limit for one reply is 65,536 tokens.
- **Chat history:** Each turn is sent back to the model, so the AI can remember earlier messages.

## What's Next

Day 02 will cover [coming soon].

---

Part of the **Learning AI from Scratch** series.
