from vector_store import ChromaVectorStore
store = ChromaVectorStore()
try:
    store.add_documents(
        ["10", "11"],
        [
            "Python is easy to learn.",
            "Artificial Intelligence is the future."
        ]
    )
except:
    pass
results = store.search("AI")
print(results)