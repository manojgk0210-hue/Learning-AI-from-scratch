# Day 07: Build a Local RAG Chatbot with Ollama, Python and Streamlit (Chat with Your PDFs Offline)

**Learn AI from scratch in Python:** Day 07 of the free **Learning AI from Scratch** series. Build a complete RAG (Retrieval-Augmented Generation) app that runs entirely on your computer. It reads your PDFs, creates embeddings with `nomic-embed-text`, finds the most relevant parts for each question, and answers with `llama3.2:3b` through Ollama. You also get a ChatGPT-style Streamlit interface and a simple retrieval test.

**Topics covered:** RAG tutorial Python, local RAG, Ollama embeddings, nomic-embed-text, Llama 3.2 RAG, chat with PDF offline, Streamlit AI chatbot, cosine similarity, chunking, retrieval evaluation, private AI chatbot.

**Series:** [Learning AI from Scratch](../README.md) | **Previous:** [Day 06](../Day-06/README.md)

---

## What You'll Learn

- How to build the full RAG pipeline: read, chunk, embed, store, retrieve, answer
- How to run embeddings and chat models locally with Ollama
- How to build a web chat UI with Streamlit
- How to measure whether retrieval finds the right document (a simple evaluation test)

## Files in This Folder

| File | What it does |
| --- | --- |
| `by-topic/` | 10 DevOps study PDFs (Linux, Docker, Kubernetes, CI/CD, Terraform, AWS, GCP/Azure, monitoring, behavioral, shell scripts) |
| `rag.py` | Reads each PDF, splits it into 800-character chunks with 100-character overlap, embeds each chunk, and saves everything to `embeddings.json` |
| `embeddings.json` | The saved index: text, source file, chunk number and vector for every chunk |
| `ask.py` | Command-line Q&A: finds the 3 best chunks, then asks the model to answer from them |
| `app.py` | Streamlit web app for the same RAG Q&A, with a **Sources** section under each answer |
| `chatgpt_app.py` | Streamlit ChatGPT-style chat with a model picker, a system prompt box and streaming replies (no PDFs) |
| `evaluate.py` | Runs 8 test questions and checks that the right PDF appears in the top 5 results |

## Prerequisites

- Python 3.10 or newer
- [Ollama](https://ollama.com/) installed and running
- About 3 GB of free disk space for the models

## Setup

### 1. Download the models

```bash
ollama pull nomic-embed-text
ollama pull llama3.2:3b
```

`nomic-embed-text` turns text into vectors. `llama3.2:3b` writes the answers.

### 2. Install the Python packages

```bash
pip install ollama numpy pypdf streamlit
```

### 3. Build the index (only once, or after you change the PDFs)

```bash
cd Day-07
python rag.py
```

This creates `embeddings.json`. If the file already exists, you can skip this step.

## Running the Apps

**Command-line Q&A**

```bash
python ask.py
```

Type a question, and the answer shows the sources it used. Type `quit` to exit.

**RAG web app**

```bash
streamlit run app.py
```

**ChatGPT-style chat (no PDFs)**

```bash
streamlit run chatgpt_app.py
```

**Retrieval test**

```bash
python evaluate.py
```

Example output:

```
[PASS] What does a Service do in Kubernetes?
       expected: 03_Kubernetes.pdf
       got:      03_Kubernetes.pdf, 02_Docker_Containers.pdf

Score: 8/8 (100%)
```

## How the RAG Pipeline Works

1. **Read:** `extract_text()` reads every page of each PDF with `pypdf`.
2. **Chunk:** The text is cut into 800-character pieces that overlap by 100 characters.
3. **Embed:** Each chunk is converted to a vector with `nomic-embed-text`.
4. **Store:** Chunks, sources and vectors are saved in `embeddings.json`.
5. **Retrieve:** For a question, the code embeds the question and ranks every chunk by cosine similarity.
6. **Generate:** The top chunks are placed in the prompt, and `llama3.2:3b` answers using only that context.

## Key Concepts

- **RAG:** The model does not need to memorise your documents. It gets the relevant parts at question time.
- **Embeddings:** Numbers that represent meaning. Similar text gets similar vectors.
- **Top-K retrieval:** Only the K most similar chunks (here 3 in `ask.py` and `app.py`) are sent to the model.
- **Evaluation:** `evaluate.py` checks retrieval quality. If a test fails, try a different chunk size or more results (`TOP_K`).
- **Fully local:** After the models are downloaded, no data leaves your computer.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `FileNotFoundError: embeddings.json` | Run `python rag.py` first, from inside `Day-07` |
| `model not found` | Run the `ollama pull` commands in Setup |
| `No text found` in `rag.py` | The PDF is scanned. Use OCR first |
| Streamlit says `command not found` | Run `pip install streamlit`, then use `python -m streamlit run app.py` |
| Answers say "I don't know" | Try a more specific question, or raise `TOP_K` in `ask.py` or `app.py` |

---

Part of the **Learning AI from Scratch** series. Keywords: local RAG, Ollama RAG tutorial, chat with PDF offline, Streamlit chatbot, nomic-embed-text, Llama 3.2, Python AI project, build RAG from scratch.
