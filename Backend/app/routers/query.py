from fastapi import APIRouter
from core.chroma_client import get_chroma_client
from core.embeddings import embeddings
from langchain.chat_models import ChatOpenAI

router = APIRouter()

@router.post("/")
def ask_question(question: str):
    client = get_chroma_client()
    collection = client.get_collection("documents")

    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    context = "\n".join(results["documents"][0])

    llm = ChatOpenAI()

    answer = llm.invoke(f"Answer using this context:\n{context}\n\nQuestion: {question}")

    return {"answer": answer.content}
