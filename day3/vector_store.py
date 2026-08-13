import chromadb

class ChromaVectorStore:
    def __init__(self):
        self.client = chromadb.PersistentClient(path="./db")
        self.collection = self.client.get_or_create_collection(
            name="students_notes"
        )

    def add_documents(self, ids, documents):
        self.collection.add(
            ids=ids,
            documents=documents
        )

    def search(self, query, n=2):
        result = self.collection.query(
            query_texts=[query],
            n_results=n
        )
        return result["documents"]