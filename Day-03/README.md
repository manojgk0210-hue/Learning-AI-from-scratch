# Day 03: Chat with a PDF using Python and Gemini (Whole-Document Approach, No RAG Yet)

**Learn AI from scratch in Python:** Day 03 of the free **Learning AI from Scratch** series. Send a whole PDF to the Gemini API and ask questions about it. You will see why this simple approach works for one question but breaks down for follow-ups, which sets up RAG in Day 04.

**Topics covered:** chat with PDF Python, PDF to Gemini, multimodal PDF input, context window, token cost, conversation memory limits, why RAG is needed.

**Series:** [Learning AI from Scratch](../README.md) | **Previous:** [Day 02](../Day-02/README.md) | **Next:** [Day 04: Embeddings and 3D Visualization](../Day-04/README.md)

In Day 02, the chatbot could read text we typed and images we attached. In Day 03, it reads a PDF from our own computer. The `/file` command sends the whole PDF to Gemini together with our question. Gemini reads the pages and answers from them.

The important lesson: the PDF is only read for the question it was attached to. Follow-up questions don't have the document. Later days fix this with RAG (chunking and embeddings in Day 04 and Day 05, local RAG in Day 07).

## What You'll Learn

- How a PDF is sent to Gemini as raw bytes, without extracting its text in our code
- How a question and a document are combined into one request
- Why each `/file` question uses many input tokens
- Why follow-up questions can't see the PDF, and why only the question is saved to history
- The limit of this approach, which leads into RAG on Day 04

## Prerequisites

- Completed Day 01 and Day 02
- Python 3.13 and your virtual environment
- A Gemini API key in `.env`
- A PDF file you want to test with

## Project Structure

```
Day-03/
├── venv/                                    # Virtual environment
├── image/                                   # Images for /image (from Day 02)
├── app.py                                   # Chatbot with /file support
├── chat_history.json                        # Created automatically
├── Don_t Believe Everything You Think.pdf   # Your test PDF
└── README.md
```

## Setup

### 1. Activate the virtual environment

```bash
source venv/Scripts/activate
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install google-genai python-dotenv
```

### 3. Create the `.env` file

```dotenv
MODEL=gemini-2.5-flash
GEMINI_API_KEY=your_api_key_here

# Optional
TEMPERATURE=0.7
MAX_OUTPUT_TOKENS=1024
MAX_MESSAGES=20
SYSTEM_PROMPT=You are a friendly AI tutor. Explain things simply and use short examples. When given a document, answer from it and say so if the answer is not in it.
```

Keep secrets out of Git:

```gitignore
.env
venv/
chat_history.json
```

### 4. Put your PDF in the `Day-03` folder

Run `ls` to check the exact file name.

## Running the Chatbot

```bash
python app.py
```

### Commands

| Command | Action |
| --- | --- |
| `/file <path> <question>` | Ask about a PDF or text file (sent with this question only) |
| `/image <path> <question>` | Ask about an image |
| `/temp <0.0-2.0>` | Change creativity |
| `/reset` | Clear the conversation history |
| `/exit` | Quit |

Use quotes when the file name has spaces.

## Prompts to Try

**Test 1: Summary with the file**

```
/file "Don_t Believe Everything You Think.pdf" summarize this book in 2 to 3 lines
```

Note the `[tokens]` input count. It should be large.

**Test 2: Follow-up without the file**

```
what is the exact example the author gives in the chapter on confirmation bias?
```

Note the `[tokens]` input count. It should be much smaller, because the PDF is not resent. The answer may be vague, wrong, or say the model doesn't have the document.

**Test 3: Specific detail, without the file**

```
what is the title of chapter 3 in the book?
```

If the answer is wrong or made up, the document isn't available after the first question.

**Test 4: Same question, with the file**

```
/file "Don_t Believe Everything You Think.pdf" what is the title of chapter 3 in the book?
```

The answer should now be correct, and the input token count jumps back up.

**Test 5: A specific question about the book**

```
/file "Don_t Believe Everything You Think.pdf" what does the book say about confirmation bias?
```

Compare the token count with Test 1. The whole book is still sent, even though the question only needs one topic.

## How It Works

1. `build_file_content()` checks the file extension.
2. For text files, the code reads the text and adds it to the prompt with the question.
3. For PDFs, the code reads the raw bytes with `read_bytes()` and sends them with the MIME type `application/pdf`. Our code does not extract the text. Gemini reads each page.
4. `generate_content_stream()` sends the PDF and question to Gemini and prints the reply word by word.
5. After a successful reply, only the question (with the file name) is saved to `chat_history.json`. The PDF is not saved.
6. The `[tokens]` line shows the real input count from Gemini.

## Key Concepts

- **Whole-document approach:** The full file is sent with every question that uses `/file`. Simple and accurate, but expensive for large files.
- **Raw bytes:** The PDF is sent as-is. Gemini reads both the text and the layout.
- **History:** Only the question is saved, so the document is not part of the conversation memory.
- **Context window:** The total amount the model can read in one request. A large book uses a big part of it.

## Troubleshooting

| Problem | Fix |
| --- | --- |
| `File not found` | Run `ls` to check the name, and use quotes for spaces |
| `Unsupported file type` | Use `.txt`, `.md`, `.csv`, `.py`, `.json`, `.pdf`, or an image file |
| `503 UNAVAILABLE` | The server is busy. Wait and try again |
| `429 RESOURCE_EXHAUSTED` | You reached your free-tier limit. Wait or check AI Studio |
| Slow reply on a big file | Normal for a large input. Try a shorter file |

## What's Next

Later days cover **RAG**: chunking the PDF, creating embeddings, and retrieving only the relevant chunks for each question. The document is processed once and searched every time (see Day 04, Day 05 and Day 07).

---

Part of the **Learning AI from Scratch** series.