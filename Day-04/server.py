import os
import re
import json
import numpy as np
from flask import Flask, request, jsonify, send_from_directory
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
MODEL = os.getenv("MODEL") or "gemini-2.5-flash"
EMBED_MODEL = os.getenv("EMBED_MODEL") or "gemini-embedding-001"
GRAPH_FILE = "graph.json"
NEIGHBORS = 3

app = Flask(__name__)

# graph = {"words": {word: {"vector": [...], "kind": "word" | "predicted"}},
#          "chain": [[word_a, word_b], ...]}
graph = {"words": {}, "chain": []}


def load_graph():
    global graph
    if os.path.exists(GRAPH_FILE):
        with open(GRAPH_FILE, "r", encoding="utf-8") as f:
            graph = json.load(f)


def save_graph():
    with open(GRAPH_FILE, "w", encoding="utf-8") as f:
        json.dump(graph, f)


def tokenize(sentence):
    return re.findall(r"[a-z']+", sentence.lower())


def embed(words):
    if not words:
        return {}
    result = client.models.embed_content(model=EMBED_MODEL, contents=words)
    return {w: e.values for w, e in zip(words, result.embeddings)}


def add_words(words, kind="word"):
    """Embed words that are not on the graph yet and store them."""
    new = [w for w in dict.fromkeys(words) if w not in graph["words"]]
    for word, vector in embed(new).items():
        graph["words"][word] = {"vector": vector, "kind": kind}


def predict_next(sentence):
    earlier = graph.get("sentences", [])[-10:]
    context = "\n".join(f"- {s}" for s in earlier) or "(nothing yet)"
    prompt = (
        "Facts the user told you earlier:\n"
        f"{context}\n\n"
        f'The user is typing this sentence: "{sentence}"\n\n'
        "Predict the next words of the sentence. If one of the earlier facts "
        "fits what comes next, put that word first. Otherwise use common words. "
        "Return 5 lowercase words, comma-separated, and nothing else."
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config={"temperature": 0},
    )
    candidates = [w.strip().lower().strip(".!?") for w in response.text.split(",")]
    candidates = [w for w in candidates if w and " " not in w]

    from_memory = memory_suggestions(sentence)
    combined = from_memory + [w for w in candidates if w not in from_memory]
    return combined[:5]


def memory_suggestions(sentence):
    """Find the next word after the same ending in an earlier sentence."""
    tokens = tokenize(sentence)
    if len(tokens) < 2:
        return []
    ending = tokens[-2:]
    found = []
    for earlier in graph.get("sentences", []):
        words = tokenize(earlier)
        for i in range(len(words) - 2):
            if words[i:i + 2] == ending and i + 2 < len(words):
                found.append(words[i + 2])
    return list(dict.fromkeys(found))


def build_view():
    """Project all words to 3D with PCA and compute links. Returns the data for the browser."""
    names = list(graph["words"])
    if len(names) < 4:
        return {"nodes": [], "links": [], "chain": []}

    vectors = np.array([graph["words"][w]["vector"] for w in names])

    centered = vectors - vectors.mean(axis=0)
    _, _, vt = np.linalg.svd(centered, full_matrices=False)
    coords = centered @ vt[:3].T
    coords = coords / np.abs(coords).max() * 100

    unit = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
    similarity = unit @ unit.T
    links = set()
    for i in range(len(names)):
        for j in np.argsort(-similarity[i])[1:NEIGHBORS + 1]:
            links.add(tuple(sorted((i, int(j)))))

    index = {w: i for i, w in enumerate(names)}
    chain = [[index[a], index[b]] for a, b in graph["chain"] if a in index and b in index]

    return {
        "nodes": [
            {"word": w, "kind": graph["words"][w]["kind"],
             "x": float(c[0]), "y": float(c[1]), "z": float(c[2])}
            for w, c in zip(names, coords)
        ],
        "links": [list(pair) for pair in sorted(links)],
        "chain": chain,
    }


@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/graph")
def get_graph():
    return jsonify(build_view())

@app.route("/add", methods=["POST"])
def add_sentence():
    sentence = request.json.get("sentence", "")
    tokens = tokenize(sentence)
    if not tokens:
        return jsonify({"error": "No words found."}), 400

    add_words(tokens)
    for a, b in zip(tokens, tokens[1:]):
        if a != b and [a, b] not in graph["chain"]:
            graph["chain"].append([a, b])

    graph.setdefault("sentences", []).append(sentence)
    save_graph()
    return jsonify(build_view())


@app.route("/predict", methods=["POST"])
def predict():
    sentence = request.json.get("sentence", "")
    tokens = tokenize(sentence)
    if not tokens:
        return jsonify({"error": "No words found."}), 400

    candidates = predict_next(sentence)
    add_words(candidates, kind="predicted")
    save_graph()
    return jsonify({"predicted": candidates, **build_view()})

if __name__ == "__main__":
    load_graph()
    app.run(port=5000, debug=False)