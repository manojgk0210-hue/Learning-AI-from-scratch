<<<<<<< HEAD
# AI Document Q&A – Understanding RAG

## Day 5: Building a Q&A System with DevOps Interview PDFs

In this project, I explored three different approaches to building an AI-powered Question & Answer system using 10 DevOps interview PDFs and the Gemini API.

The main goal is to understand how document processing, chunking, embeddings, and vector search help improve information retrieval and reduce unnecessary token usage.

## Project Overview

### Part 1 – Full PDF Upload (Without RAG)

In this approach, whenever a user asks a question, all 10 PDF documents are read and sent to the Gemini API again.

**Workflow:**
1. User asks a question.
2. Read and upload all 10 PDF documents.
3. Send the complete documents and question to Gemini.
4. Gemini processes the documents and generates an answer.

**Challenges:**
- Repeatedly processes the same documents.
- Higher input-token usage.
- Increased processing time and potential API cost.

### Part 2 – Chunking + Keyword Search

In this approach, documents are processed once and divided into smaller chunks. These chunks are stored locally and searched using keyword or text matching.

**Workflow:**
1. Load the 10 PDF documents.
2. Extract text from the PDFs.
3. Split the extracted text into smaller chunks.
4. Store the chunks locally.
5. Search for relevant chunks using keyword matching.
6. Retrieve the top 3–4 matching chunks.
7. Send the question and selected chunks to Gemini.
8. Generate an answer based on the retrieved content.

**Advantages:**
- No need to upload all PDFs for every question.
- Reduces the amount of context sent to Gemini.
- Faster retrieval for suitable keyword-based questions.

**Limitation:**

Keyword matching may miss relevant information when the user's question uses different words from the document.

### Part 3 – Chunking + Embeddings + Vector Search

This approach introduces semantic search using embeddings and a vector database.

Instead of matching only keywords, the system converts document chunks and user questions into numerical vectors called embeddings.

**Workflow:**

1. Load the 10 PDF documents.
2. Extract text and divide it into smaller chunks.
3. Convert each chunk into an embedding vector.
4. Store the vectors and original chunk text in a vector database.
5. User asks a question.
6. Convert the question into an embedding vector.
7. Perform similarity search in the vector database.
8. Retrieve the top 3–4 semantically relevant chunks.
9. Send the question and retrieved chunks to Gemini.
10. Gemini generates a context-aware answer.

**Advantages:**
- Finds relevant information based on meaning, not just exact keywords.
- Reduces repeated document processing.
- Helps retrieve relevant content even when the question uses different wording.
- Sends only selected context to the Gemini API.

## Comparison

| Feature | Part 1 | Part 2 | Part 3 |
|---|---|---|---|
| PDF processing | Every query | One-time | One-time |
| Chunking | No | Yes | Yes |
| Embeddings | No | No | Yes |
| Retrieval | Full documents | Keyword search | Semantic search |
| Vector database | No | No | Yes |
| Context sent to Gemini | Full PDFs | Selected chunks | Relevant chunks |

## Technologies Used

- Python
- Gemini API
- PDF text extraction
- Text chunking
- Embeddings
- Vector search
- Vector database

## Key Learnings

Through this project, I learned:

- Why sending complete documents for every question is inefficient.
- How chunking divides large documents into manageable sections.
- How keyword-based retrieval works.
- What embeddings are and how they represent text numerically.
- How vector similarity search retrieves semantically relevant information.
- How Retrieval-Augmented Generation (RAG) works.

## Conclusion

This project demonstrates the evolution from sending complete documents to retrieving relevant information using embeddings and vector search.

Part 1 introduces the basic document Q&A approach, Part 2 demonstrates keyword-based retrieval, and Part 3 introduces semantic retrieval using embeddings.

**The main takeaway:** Instead of sending all documents to an AI model every time, retrieve only the relevant information and provide it as context to generate a better answer.
=======
# Day 05: Chunking, Embeddings and Vector Stores for PDFs in Python (DevOps Notes RAG Project)

**Learn AI from scratch in Python:** Day 05 of the free **Learning AI from Scratch** series. This day is built in three parts. You start by sending whole PDFs to Gemini, then split them into chunks, then turn the chunks into embedding vectors and store them in a JSON vector store. Each part builds on the one before, so you can see exactly why chunking and embeddings are the foundation of RAG (Retrieval-Augmented Generation).

**Topics covered:** PDF chunking in Python, chunk size and overlap, text embeddings with Gemini, `gemini-embedding-001`, `RETRIEVAL_DOCUMENT` vs `RETRIEVAL_QUERY`, cosine similarity, JSON vector store, semantic search, RAG from scratch, DevOps interview notes, Linux, Docker, Kubernetes, Terraform, AWS, CI/CD.

**Series:** [Learning AI from Scratch](../README.md) | **Previous:** [Day 04](../Day-04/README.md) | **Next:** [Day 06: Local LLM Chat with Ollama](../Day-06/README.md)

---

## What's in This Day

The sample data is a set of DevOps study notes, one PDF per topic:

| File | Topic |
| --- | --- |
| `01_Linux_Shell_Scripting_Networking.pdf` | Linux, shell scripting, networking |
| `02_Docker_Containers.pdf` | Docker and containers |
| `03_Kubernetes.pdf` | Kubernetes |
| `04_CI_CD_Jenkins_GitOps_Ansible.pdf` | CI/CD, Jenkins, GitOps, Ansible |
| `05_Terraform_Infrastructure_as_Code.pdf` | Terraform and Infrastructure as Code |
| `06_AWS.pdf` | AWS |
| `07_GCP_Azure_DevSecOps.pdf` | GCP, Azure, DevSecOps |
| `08_Monitoring_Observability_SRE_Scale_Design.pdf` | Monitoring, observability, SRE, system design |
| `09_Behavioral_Project_Experience.pdf` | Behavioral and project interview questions |
| `10_Shell_Scripting_24_Real_Interview_Scripts.pdf` | 24 real shell scripting interview scripts |

The same PDFs are used in all three parts.

## The Three Parts

### Part 1: Whole PDFs sent with every question (`Part-1_(Normale)/`)

`main.py` sends the full PDF (or every PDF in a folder) to Gemini with each question. It is simple and accurate, but every question uses a lot of input tokens. It prints the token count so you can compare it with the next parts.

```bash
cd "Part-1_(Normale)"
python main.py
```

Type a PDF or folder path, ask a question, and type `/file` to switch documents or `/exit` to quit.

### Part 2: Chunking (`Part-2_(with_Chunking)/`)

This part splits the text into chunks without calling any AI API.

- `extract_text.py` converts every PDF in `by-topic/` to a `.txt` file in `by-topic/text/`.
- `main.py` splits the PDFs into chunks of 150 words with 20 words of overlap, then opens a small shell. Commands: `/stats`, `/list`, `/show N`, `/save`, `/exit`.
- `test_gemini.py` checks the Gemini connection, then picks the chunks with the most matching words for each question and sends only those to Gemini.
- `chunks.json` holds the saved chunks.

```bash
cd "Part-2_(with_Chunking)"
python extract_text.py      # optional: make plain text files
python main.py              # explore the chunks
python test_gemini.py       # ask questions using the best chunks
```

Keyword matching is a simple first step. It misses synonyms, for example "container" and "Docker" are only matched if they share a word. Part 3 fixes this with embeddings.

### Part 3: Embeddings and a vector store (`Part-3_(Chunking_and_embedding)/`)

This part turns every chunk into a vector with `gemini-embedding-001` and saves them to `vector_store.json`.

- `embeddings.py` reads the PDFs, splits them into 300-word chunks with 30 words of overlap, embeds them in batches of 50 (using 768 dimensions), and searches by cosine similarity. Chunks are embedded with the `RETRIEVAL_DOCUMENT` task type and questions with `RETRIEVAL_QUERY`.
- `main.py` loads the saved store (or builds it on the first run) and answers questions. It asks Gemini to answer from the notes first, and to label any general knowledge clearly.
- The store is rebuilt only when the PDFs or settings change. Use `/rebuild` to force a rebuild.

```bash
cd "Part-3_(Chunking_and_embedding)"
pip install google-genai python-dotenv pypdf
python main.py
```

Create a `.env` file in the folder with your `GEMINI_API_KEY`. Optional settings: `MODEL` and `EMBED_MODEL`.

> The first build embeds every chunk, so it takes a few minutes and uses part of your free-tier rate limit. The code waits between batches and retries after a `429` error.

## How the Parts Connect

| Part | Chunking | Embeddings | Search | Sends to Gemini |
| --- | --- | --- | --- | --- |
| 1 | No | No | No | Whole PDFs, every question |
| 2 | Yes (150 words) | No | Keyword overlap | Best matching chunks |
| 3 | Yes (300 words) | Yes (vector store) | Cosine similarity | Best matching chunks |

## Key Concepts

- **Chunking:** Splitting a long document into smaller pieces so only relevant parts are sent to the model.
- **Overlap:** Words shared between neighbouring chunks, so a sentence cut at a boundary is still found.
- **Embedding:** A list of numbers that represents the meaning of a piece of text.
- **Cosine similarity:** A score from -1 to 1 that measures how close two vectors point. Close to 1 means similar meaning.
- **Vector store:** A place to save chunks and their vectors. Here it is a simple JSON file.
- **RAG:** Retrieve the most relevant chunks first, then ask the LLM to answer using only those chunks.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `No PDF files found` | Check that the PDFs are inside `by-topic/` in the folder you run the script from |
| `429 RESOURCE_EXHAUSTED` | Free-tier limit reached. Wait a minute and run again; the code already waits between batches |
| `The saved store is out of date` | The PDFs or settings changed. The store rebuilds automatically |
| `No text found` | The PDF is a scanned image. Use OCR before chunking |

---

Part of the **Learning AI from Scratch** series. Keywords: AI from scratch, RAG tutorial, Python embeddings, PDF chatbot, vector store, chunking.
>>>>>>> cb38293 (day 6and day 7)
