from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI

from app.api.routes.documents import router as documents_router
from app.api.routes.retrieval import router as retrieval_router
from app.api.routes.reranking import router as reranking_router
from app.api.routes.ask import router as ask_router

app = FastAPI(
    title="Intelligent RAG Engine",
    version="1.0.0",
)


app.include_router(documents_router)
app.include_router(retrieval_router)
app.include_router(reranking_router)
app.include_router(ask_router)


@app.get("/health")
def health():

    return {
        "status": "ok"
    }