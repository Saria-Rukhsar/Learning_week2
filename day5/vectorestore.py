import chromadb
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

client = chromadb.PersistentClient(path="./chroma_db")

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def get_user_collection(user_id: str):
    return client.get_or_create_collection(
        name=f"user_{user_id}"
    )

def store_chunks(user_id: str, chunks: list[Document]):
    collection = get_user_collection(user_id)
    texts = [
        chunk.page_content
        for chunk in chunks
    ]
    vectors = embeddings.embed_documents(texts)
    ids = [
        f"{user_id}_chunk_{i}"
        for i in range(len(chunks))
    ]
    metadatas = [
        chunk.metadata
        for chunk in chunks
    ]
    collection.add(
        ids=ids,
        documents=texts,
        embeddings=vectors,
        metadatas=metadatas,
    )
    return {
        "user_id": user_id,
        "chunks_stored": len(chunks),
    }

def get_chunks(
    user_id: str,
    query: str,
    top_k: int = 5
):
    collection = get_user_collection(user_id)
    query_vector = embeddings.embed_query(query)
    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k,
    )
    return results