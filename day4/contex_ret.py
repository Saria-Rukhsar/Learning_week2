from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_classic.retrievers import (
    ContextualCompressionRetriever
)
from langchain_classic.retrievers.document_compressors import (
    LLMChainExtractor
)
from langchain_ollama import ChatOllama
from document_chunks import docs

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)
vectorstore = FAISS.from_documents(
    docs,
    embeddings
)
vector_retriever = vectorstore.as_retriever(
    search_kwargs={"k": 3}
)
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)
compressor = LLMChainExtractor.from_llm(
    llm
)
compression_retriever = ContextualCompressionRetriever(
    base_retriever=vector_retriever,
    base_compressor=compressor
)
query = "How many annual leaves do employees get?"
results = compression_retriever.invoke(query)

for i, doc in enumerate(results, start=1):
    print(f"\n--- Document {i} ---")
    print(doc.page_content)