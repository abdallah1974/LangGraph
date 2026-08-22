from fastapi import APIRouter, Depends

from app.core.services import get_retrieval_service
from app.models.requests import RerankRequest
from app.services.retrieval_service import RetrievalService


router = APIRouter(
    prefix="/rerank",
    tags=["Reranking"],
)


@router.post("")
def rerank(
    request: RerankRequest,
    retrieval_service: RetrievalService = Depends(
        get_retrieval_service
    ),
):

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