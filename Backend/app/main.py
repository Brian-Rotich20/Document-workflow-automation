from fastapi import FastAPI
from app.routers import upload, query

app = FastAPI()

app.include_router(upload.router, prefix="/upload")
app.include_router(query.router, prefix="/query")

@app.get("/")
def home():
    return {"message": "AI Document Workflow System Running"}
