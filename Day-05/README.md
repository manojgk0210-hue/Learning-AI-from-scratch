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
