import chromadb

# Persistent database (disk par save hogi)
client = chromadb.PersistentClient(path="./chroma_db")

# Collection create/get
collection = client.get_or_create_collection(
    name="students_notes"
)

print(f"Collection Name : {collection.name}")

# Sample Data
documents = [
    "Python is a programming language.",
    "Machine Learning is a subset of AI.",
    "ChatGPT is developed by OpenAI.",
    "Vector databases store embeddings."
]

ids = ["1", "2", "3", "4"]

# Insert Data
collection.add(
    documents=documents,
    ids=ids
)

print("Documents inserted successfully!")

# Similarity Search
result = collection.query(
    query_texts=["What is AI?"],
    n_results=2
)

print("\nSearch Result:\n")
print(result["documents"])