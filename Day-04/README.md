# Day 04: AI Embeddings Explained with an Interactive 3D Visualization (Python, Gemini)

**Learn AI embeddings from scratch:** Day 04 of the free **Learning AI from Scratch** series. Turn words into numerical vectors with a Gemini embedding model and explore them on an interactive 3D embedding map in your browser. Beginner-friendly, with Python and Flask.

**Topics covered:** AI embeddings explained, text embeddings, vector space, word vectors, 3D embedding visualization, PCA, next-word prediction, semantic search basics, Flask web app, Gemini embedding API.

**Series:** [Learning AI from Scratch](../README.md) | **Previous:** [Day 03](../Day-03/README.md) | **Next:** [Day 05: Chunking and Embedding PDFs](../Day-05/README.md)

A hands-on learning project that explores how AI represents text as
numerical vectors and how those representations can be visualized in a
3D embedding map.

This project is part of my ongoing AI learning practice. The goal is to
understand the idea behind embeddings by experimenting with text,
observing word relationships, and viewing the resulting representation
in an interactive visualization.

## What Are AI Embeddings?

AI embeddings are numerical representations of text. An embedding model
converts a word, sentence, or document into a list of numbers called a
**vector**.

These vectors help machine-learning systems represent patterns and
relationships in language. Texts with related meanings can have vectors
that are closer together in the embedding space, depending on the model
and the task.

An embedding vector can contain many dimensions. These dimensions are
learned by the model; they usually do not correspond to simple,
individually readable labels such as "gender," "age," or "location."

## What I Explored

-   The basic idea of text embeddings.
-   How text is converted into numerical vector data.
-   Why embedding vectors can have many dimensions.
-   How vector representations can capture relationships between words
    and sentences.
-   How a 3D visualization can help us explore and understand embedding
    relationships.
-   How vector representations can support tasks such as semantic search
    and retrieval.

## Interactive Embedding Map

The project includes an interactive embedding-map view.

From the interface, I can:

-   Enter text and add it to the map.
-   Use the **Predict next** option to explore a next-word prediction.
-   View words as points in a 3D-style graph.
-   Drag the graph to rotate it.
-   Scroll to zoom in and out.
-   Select a word to view its details.
-   Observe the green arrows that follow the sentences.

The map is a visual aid. A 3D projection is a simplified view of the
underlying vector data, which may contain hundreds or thousands of
dimensions.

## Understanding Features Through an Example

Imagine describing a cat using ordinary information:

  Example detail    Value
  ----------------- -------------
  Animal            Cat
  Location          Living room
  Category          Pet
  Age description   Young

These are human-readable details that help us describe the example. An
embedding model does **not** necessarily store each detail in a separate
vector dimension. Instead, it learns numerical patterns from its
training data and represents the input as a vector.

## How the Concept Works

1.  **Input text:** Provide a word, sentence, or document.
2.  **Embedding model:** The model processes the text.
3.  **Vector output:** The model returns a list of numerical values.
4.  **Vector space:** The vector can be compared with other vectors
    using a similarity measure.
5.  **Visualization:** A dimensionality-reduction or projection method
    can map high-dimensional vectors into 2D or 3D for exploration.

## Technologies and Concepts

-   Python
-   Text embeddings
-   Numerical vectors
-   Vector space
-   3D visualization
-   Word relationships
-   Next-word prediction

## Running the Project

The project was explored through a local web interface. The browser
screenshot showed the application at:

``` text
http://127.0.0.1:5000
```

To run the project on your machine, first open the project folder and
activate the Python environment you use for it. Then install the
dependencies listed by your project and start the application using its
actual entry-point file.

## Running the Project

```bash
# from the Day-04 folder, with your virtual environment active
pip install flask numpy google-genai python-dotenv
```

Create a `.env` file in `Day-04` with your `GEMINI_API_KEY` and, optionally, `MODEL` and `EMBED_MODEL`. Then start the web server:

```bash
python server.py
```

Open `http://127.0.0.1:5000` in your browser. `server.py` serves `index.html` and exposes the `/add`, `/predict` and `/graph` endpoints.

Other files in this folder:

- `index.py`: reads a PDF, splits it into chunks and builds a JSON index with embeddings (`chunks.json`). It is the groundwork for the later RAG days.
- `test.py`: a quick check that prints how many dimensions an embedding has.
- `embeddings.json`, `graph.json`, `chunks.json`: data files the project saves.

## What I Learned

This practical exercise helped me connect the theory of embeddings with
a visual example. I learned that text can be represented as numerical
vectors, that vector relationships can be explored through similarity,
and that a 3D map can make some of those relationships easier to see.

I also learned that the visible points in a 3D map are a projection of
high-dimensional data---not the original embedding dimensions
themselves.

## Possible Applications of Embeddings

-   Semantic search
-   Document retrieval
-   Chatbots and question-answering systems
-   Recommendation systems
-   Retrieval-Augmented Generation (RAG)

## Project Screenshots

Add screenshots or a short demo GIF here to show the interactive
embedding map.

``` md
## Screenshot
![Day 04 - 3D Embedding Map](https://raw.githubusercontent.com/manojgk0210-hue/Learning-AI-from-scratch/main/Day-04/1229.png)

```

Replace the example path above with the actual screenshot path in your
repository.

## Learning Notes

This README documents what I explored in this learning session. It is
intended as a learning project, not as a claim that the visualization
exposes the individual human-readable features learned by an embedding
model.

------------------------------------------------------------------------

**Day 04 -- AI Learning \| The Kaizen Hub**

Learn • Build • Grow
