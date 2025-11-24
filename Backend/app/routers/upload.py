from fastapi import APIRouter, UploadFile
from app.core.loader import load_document
from app.core.embeddings import embeddings
from app.core.chroma_client import get_chroma_client
import os

router = APIRouter()

UPLOAD_DIR = "uploaded_docs/"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/")
async def upload_document(file: UploadFile):
    filepath = f"{UPLOAD_DIR}{file.filename}"

    with open(filepath, "wb") as f:
        f.write(await file.read())

    docs = load_document(filepath)

    texts = [d.page_content for d in docs]

    client = get_chroma_client()
    collection = client.get_or_create_collection(name="documents")

    collection.add(
        documents=texts,
        embeddings=embeddings.embed_documents(texts),
        ids=[f"{file.filename}_{i}" for i in range(len(texts))]
    )

    return {"message": "Uploaded & indexed", "pages": len(texts)}
