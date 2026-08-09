from fastapi import APIRouter

from app.models.requests import RetrieveRequest
from app.services.retrieval_service import RetrievalService


router = APIRouter(
    prefix="/retrieve",
    tags=["Retrieval"]
)

retrieval_service = RetrievalService()


@router.post("")
def retrieve(request: RetrieveRequest):

    results = retrieval_service.retrieve(
        query=request.query,
        top_k=request.top_k
    )

    return {
        "query": request.query,
        "count": len(results),
        "results": results,
    }