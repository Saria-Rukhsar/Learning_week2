'''import time
from sentence_transformers import SentenceTransformer

# HuggingFace Model
model = SentenceTransformer("all-MiniLM-L6-v2")
text = "Artificial Intelligence is changing the world."
start = time.time()
embedding = model.encode(text)
end = time.time()

print("=" * 50)
print("MODEL : HuggingFace (all-MiniLM-L6-v2)")
print("=" * 50)

print(f"Embedding Dimension : {len(embedding)}")
print(f"Execution Time      : {end-start:.4f} sec")

print("\nFirst 10 values:")
print(embedding[:10])'''

import os
import cohere
from dotenv import load_dotenv

load_dotenv("day3/.env")

co = cohere.Client(os.getenv("COHERE_API_KEY"))

response = co.embed(
    texts=["Artificial Intelligence is changing the world."],
    model="embed-english-v3.0",
    input_type="search_document"
)

embedding = response.embeddings[0]

print(len(embedding))
print(embedding[:10])