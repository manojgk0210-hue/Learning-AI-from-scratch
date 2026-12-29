import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

EMBED_MODEL = os.getenv("EMBED_MODEL") or "gemini-embedding-2"

result = client.models.embed_content(
    model=EMBED_MODEL,
    contents="What is the meaning of life?",
)

embedding = result.embeddings[0].values

print("Number of dimensions:", len(embedding))
print("First 5 numbers:", embedding[:20])