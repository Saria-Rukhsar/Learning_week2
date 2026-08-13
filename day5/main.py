from fastapi import FastAPI, UploadFile, File
from pathlib import Path
import shutil
from ingestion import load_and_split_document
from chat import router as chat_router

app = FastAPI(
    title="RAG Backend",
    description="FastAPI backend for our RAG system",
    version="1.0.0",
)

@app.get("/")
def root():
    return {
        "message": "RAG Backend is running"
    }

@app.post("/upload")
async def upload_document(
    user_id: str,
    file: UploadFile = File(...)
):
    upload_dir = Path("uploads")
    upload_dir.mkdir(exist_ok=True)
    file_path = upload_dir / file.filename
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    result = load_and_split_document(
        str(file_path),
        user_id
    )
    return {
        "filename": file.filename,
        **result
    }
app.include_router(chat_router)