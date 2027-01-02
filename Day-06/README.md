# Day 06: Run a Local AI Chatbot with Ollama and Llama 3.2 in Python (No API Key)

**Learn AI from scratch in Python:** Day 06 of the free **Learning AI from Scratch** series. Run a large language model (LLM) on your own computer with Ollama, and chat with Meta's Llama 3.2 (3B) from a short Python terminal program. No API key, no cloud bill, and your conversations stay on your machine.

**Topics covered:** Ollama tutorial, run LLM locally, Llama 3.2 Python, local AI chatbot, Ollama Python library, chat history, cloud vs local LLM, offline AI.

**Series:** [Learning AI from Scratch](../README.md) | **Previous:** [Day 05](../Day-05/README.md) | **Next:** [Day 07: Local RAG Chatbot with Ollama and Streamlit](../Day-07/README.md)

---

## What You'll Learn

- The difference between cloud LLMs (Gemini, OpenAI) and local LLMs (Ollama)
- How to download and run an open-source model with Ollama
- How to call a local model from Python with the `ollama` package
- How chat history works: each message is sent back to the model, so it remembers the conversation

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running on your computer
- About 3 GB of free disk space for the model
- Basic Python knowledge

## Setup

### 1. Download the model

```bash
ollama pull llama3.2:3b
```

### 2. Install the Python package

```bash
pip install ollama
```

### 3. Run the chatbot

```bash
cd Day-06
python chat.py
```

Type a message and press Enter. Type `exit` or `quit` to stop.

## How `chat.py` Works

1. `history` is a list that stores every message (user and assistant).
2. Each time you type, the message is added to `history`.
3. `ollama.chat()` sends the whole `history` to `llama3.2:3b` and returns the reply.
4. The reply is added to `history` too, so the next question has context.

The file also has a commented-out example at the top. It is a one-off request with no history, which is a good way to see the raw response format: `response["message"]["content"]`.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `connection refused` or `could not connect to ollama` | Start the Ollama app, or run `ollama serve` in a terminal |
| `model 'llama3.2:3b' not found` | Run `ollama pull llama3.2:3b` first |
| Very slow replies | Normal on computers without a good GPU. Try `llama3.2:1b` for a smaller, faster model |

## What's Next

Day 07 uses Ollama for both embeddings and chat, and builds a RAG chatbot that answers from your PDFs, with a Streamlit web interface.

---

Part of the **Learning AI from Scratch** series. Keywords: run LLM locally, Ollama Python, Llama 3.2 chatbot, offline AI chatbot, local AI.
