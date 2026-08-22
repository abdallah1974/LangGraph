from fastapi import APIRouter, Depends

from app.core.services import get_retrieval_service
from app.models.requests import RetrieveRequest
from app.services.retrieval_service import RetrievalService


router = APIRouter(
    prefix="/retrieve",
    tags=["Retrieval"]
)


@router.post("")
def retrieve(
    request: RetrieveRequest,
    retrieval_service: RetrievalService = Depends(
        get_retrieval_service
    ),
):

    results = retrieval_service.retrieve(
        query=request.query,
        top_k=request.top_k
    )

    return {
        "query": request.query,
        "count": len(results),
        "results": results,
    }