# Learning AI From Scratch: Free Python AI Tutorial Series (Gemini, Ollama, RAG, MCP, AI Agents)

**Learn AI from scratch with Python.** This free, hands-on repository teaches Artificial Intelligence step by step, from your very first API call to building a local RAG chatbot. Every day has a working Python project, a beginner-friendly README, and setup instructions you can follow on Windows, macOS or Linux.

**Keywords:** learn AI from scratch, AI tutorial for beginners, Python AI projects, Gemini API tutorial, OpenAI API Python, build AI chatbot Python, chat with PDF, RAG tutorial, embeddings explained, vector database, ChromaDB, Ollama tutorial, run LLM locally, Llama 3.2, MCP server tutorial, Model Context Protocol, AI agents tutorial, LangChain, LangGraph, Streamlit AI app.

---

## Start Here

| Day | Project | What you build | Key topics |
| --- | --- | --- | --- |
| [Day 01](Day-01/README.md) | First AI chatbot | Terminal chatbot with the free Gemini API | API keys, `.env`, LLM basics, chat history |
| [Day 02](Day-02/README.md) | Smarter chatbot | Streaming chatbot with system prompts and image input | Streaming, system prompt, temperature, tokens |
| [Day 03](Day-03/README.md) | Chat with a PDF | Ask questions about a whole PDF | Multimodal input, context window, why RAG is needed |
| [Day 04](Day-04/README.md) | Embeddings explained | Interactive 3D embedding map in the browser | Embeddings, vector space, PCA, Flask |
| [Day 05](Day-05/README.md) | Chunking and vector store | Three-part PDF RAG project on DevOps notes | Chunking, overlap, Gemini embeddings, cosine similarity |
| [Day 06](Day-06/README.md) | Local AI chatbot | Chatbot running Llama 3.2 on your own computer with Ollama | Run LLM locally, Ollama Python, offline AI |
| [Day 07](Day-07/README.md) | Local RAG app | Chat with your PDFs offline, with a Streamlit web UI | Local RAG, nomic-embed-text, retrieval evaluation |

Day 08 (custom MCP server) is in progress, and more days will be added.

## What Are We Going to Learn?

This series starts from the absolute basics and gradually moves towards building our own AI-powered applications.

### Phase 1: AI Fundamentals and API Integration

- Understanding Artificial Intelligence and Large Language Models (LLMs).
- Understanding what APIs are and how they work.
- Learning API requests and responses.
- Understanding API keys, tokens and authentication.
- Connecting Python applications with AI providers such as Google Gemini and OpenAI.
- Building our first AI chatbot using Python.
- Chatting with AI directly from the VS Code terminal.
- Understanding prompts, responses and conversation history.

**Project:** Build a basic AI chatbot using Python and an AI API. (Days 01 to 03)

### Phase 2: Working with Documents and AI (RAG)

- Understanding how AI works with external data.
- Reading and processing PDF documents using Python.
- Extracting text from PDF files.
- Understanding text chunking and embeddings.
- Learning what vector databases are and why we need them.
- Storing document embeddings in a vector database.
- Understanding similarity search and retrieval.
- Connecting retrieved information with an LLM.
- Building a chatbot that answers questions based on our own PDF documents.

**Project:** Build a PDF Chatbot that answers questions using your own documents. (Days 04 to 05)

### Phase 3: Local LLMs and Ollama

- Understanding what local LLMs are.
- Understanding the difference between cloud-based and local AI models.
- Introduction to Ollama.
- Downloading and running open-source LLMs locally.
- Exploring models such as Llama and other supported models.
- Sending prompts to locally running models.
- Understanding how Ollama handles requests and responses.
- Integrating Ollama with Python.
- Creating our own API-based interface for local AI models.
- Building a ChatGPT-like application using locally running LLMs.

**Project:** Build a local AI chatbot using Ollama and Python. (Days 06 to 07)

### Phase 4: Building Custom MCP Servers

- Understanding Model Context Protocol (MCP).
- Why MCP is useful in AI applications.
- Understanding MCP clients, servers and tools.
- Exploring existing open-source MCP servers.
- Building our own custom MCP server using Python.
- Creating custom tools and exposing them through MCP.
- Connecting MCP servers with AI applications.
- Integrating external tools and services with AI assistants.
- Understanding how AI models interact with external tools.

**Project:** Build and connect your own custom MCP server. (Day 08, in progress)

### Phase 5: AI Agents and Agentic Workflows

- Understanding what AI agents are.
- Difference between a normal chatbot and an AI agent.
- Understanding tool calling and function calling.
- Building AI applications that can interact with external tools.
- Understanding memory and context in AI applications.
- Introduction to agentic workflows.
- Exploring frameworks such as LangChain and LangGraph.
- Building AI agents that can perform tasks using tools.
- Connecting APIs, MCP servers and LLMs in agentic applications.

**Project:** Build an AI agent that can understand requests and perform tasks using tools. (Planned)

### Phase 6: Real-World AI Applications

- Building practical AI-powered applications.
- Working with multiple documents and data sources.
- Creating AI application APIs using Python.
- Integrating AI applications with frontend interfaces.
- Exploring chatbot deployment.
- Understanding application security and API-key management.
- Working with Docker and deployment fundamentals.
- Exploring real-world use cases of AI automation.

**Project:** Build and deploy an end-to-end AI-powered application. (Planned)

---

## Technologies and Tools

Throughout this series, we will explore and work with:

| Category | Technologies |
|---|---|
| Programming | Python |
| AI Providers | Google Gemini, OpenAI |
| Local LLMs | Ollama, Llama 3.2 and other open models |
| APIs | REST APIs, API Authentication |
| Documents | PDF Processing (pypdf) |
| Embeddings | Gemini embeddings, nomic-embed-text |
| Vector Databases | JSON vector store, ChromaDB and other vector databases |
| AI Architecture | RAG (Retrieval-Augmented Generation) |
| AI Integration | MCP (Model Context Protocol) |
| AI Frameworks | LangChain, LangGraph |
| Web UI | Flask, Streamlit |
| Development | VS Code, Git, GitHub |
| Deployment | Docker and APIs |

*Technologies and projects may evolve as the series progresses.*

## Learning Approach

Every episode will focus on practical implementation.

1. Understand the concept in simple terms.
2. Explore the technology and how it works.
3. Write Python code from scratch.
4. Build a working project.
5. Test the application and understand its output.
6. Upload the source code and instructions to this repository.

## Repository Structure

```text
Learning-AI-from-scratch/
│
├── README.md
│
├── Day-01/   First AI chatbot (Gemini API)
├── Day-02/   Streaming, system prompts, images (Gemini API)
├── Day-03/   Chat with a PDF (Gemini API)
├── Day-04/   Embeddings and 3D visualization (Flask)
├── Day-05/   PDF chunking and vector store (3 parts)
├── Day-06/   Local chatbot with Ollama
├── Day-07/   Local RAG app with Ollama and Streamlit
└── Day-08/   Custom MCP server (in progress)
```

Each day folder contains the source code, a project explanation, installation instructions and steps to run the application. Do not commit `.env` files or `venv/` folders; the `.gitignore` in this repository already excludes them.

## Prerequisites

- Python 3.10 or newer (Day 01 and 02 instructions use Python 3.13)
- A free [Gemini API key](https://aistudio.google.com/) for Days 01 to 05
- [Ollama](https://ollama.com/) for Days 06 and 07
- Git and VS Code (recommended)

## Who Can Follow This Series?

- Beginners who want to start learning AI from scratch.
- Python developers interested in AI development.
- Students and freshers exploring Generative AI.
- Developers interested in LLMs, RAG and MCP.
- Anyone interested in building practical AI applications.

Basic Python knowledge will be helpful. We will explain the AI concepts step by step.

## Frequently Asked Questions

**Do I need to pay to learn AI with this series?**
No. Days 01 to 05 use the free tier of the Gemini API. Days 06 and 07 run entirely on your computer with Ollama.

**Can I learn AI from scratch without a machine learning background?**
Yes. Each day starts with the concept in plain language, then moves to code.

**What is RAG, and where do I learn it?**
RAG (Retrieval-Augmented Generation) lets an AI answer from your own documents. You build it step by step in Day 03 (the problem), Day 05 (chunking and embeddings) and Day 07 (a complete local app).

**Can I run an AI chatbot without an internet connection or API key?**
Yes. See [Day 06](Day-06/README.md) and [Day 07](Day-07/README.md) for Ollama-based projects.

## Follow the Series

**YouTube Channel:** The Kaizen Hub

Subscribe to follow the complete Learning AI From Scratch series and build projects along with me.

**Learn. Build. Experiment. Repeat.**

Let's explore the world of Artificial Intelligence together!

---

*This is a continuously evolving learning repository. New projects, code examples and technologies will be added as the series progresses.*
