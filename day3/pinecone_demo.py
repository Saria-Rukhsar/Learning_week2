import os
from dotenv import load_dotenv
from pinecone import Pinecone, ServerlessSpec

load_dotenv("day3/.env")
pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
index_name = "day3-demo"

# Create index if not exists
if index_name not in pc.list_indexes().names():
    pc.create_index(
        name=index_name,
        dimension=384,
        metric="cosine",
        spec=ServerlessSpec(
            cloud="aws",
            region="us-east-1"
        )
    )
print("Pinecone Index Ready!")

index = pc.Index(index_name)
# Sample vectors
index.upsert(
    vectors=[
        ("1", [0.1] * 384, {"topic": "python"}),
        ("2", [0.2] * 384, {"topic": "ai"}),
        ("3", [0.3] * 384, {"topic": "database"}),
    ]
)
print("Vectors Uploaded!")

result = index.query(
    vector=[0.2] * 384,
    top_k=2,
    include_metadata=True
)
print(result)