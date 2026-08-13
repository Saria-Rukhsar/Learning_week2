from langchain_community.retrievers import BM25Retriever
from document_chunks import docs

bm25_retriever = BM25Retriever.from_documents(
    docs
)

bm25_retriever.k = 3

results = bm25_retriever.invoke(
    "annual leave"
)

for doc in results:
    print(doc.page_content)