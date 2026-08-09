from fastapi import APIRouter

from app.models.requests import RerankRequest
from app.services.retrieval_service import RetrievalService


router = APIRouter(
    prefix="/rerank",
    tags=["Reranking"],
)

retrieval_service = RetrievalService()


@router.post("")
def rerank(request: RerankRequest):

    results = retrieval_service.reranked_search(
        query=request.query,
        retrieve_k=request.retrieve_k,
        top_k=request.top_k,
    )

    return {
        "query": request.query,
        "retrieved": request.retrieve_k,
        "returned": len(results),
        "results": results,
    }