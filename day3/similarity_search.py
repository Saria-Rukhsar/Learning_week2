import chromadb
client = chromadb.PersistentClient(path="./db")
collection = client.get_or_create_collection(
    name="courses"
)

# Clear old data (optional)
try:
    collection.delete(ids=["1", "2", "3", "4"])
except:
    pass

# Add documents with metadata
collection.add(
    documents=[
        "Python is a programming language.",
        "Machine Learning is part of AI.",
        "SQL is used for databases.",
        "Deep Learning uses Neural Networks."
    ],
    metadatas=[
        {"category": "Programming"},
        {"category": "AI"},
        {"category": "Database"},
        {"category": "AI"}
    ],
    ids=["1", "2", "3", "4"]
)

# Similarity Search + Filter
results = collection.query(
    query_texts=["Artificial Intelligence"],
    where={"category": "AI"},
    n_results=2
)

print("="*50)
print("Filtered Results")
print("="*50)
print(results["documents"])