from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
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

results = vector_retriever.invoke(
    "How many vacation days do employees get?"
)
for doc in results:
    print(doc.page_content)