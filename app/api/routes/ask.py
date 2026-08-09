from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.graph.graph import rag_graph


router = APIRouter(
    prefix="/ask",
    tags=["RAG"],
)


class AskRequest(BaseModel):

    query: str = Field(
        ...,
        min_length=1,
    )


@router.post("")
def ask(request: AskRequest):

    # ---------------------------------------------
    # Run LangGraph
    # ---------------------------------------------

    result = rag_graph.invoke(
        {
            "query": request.query,
            "rewrite_count": 0,
        }
    )

    # ---------------------------------------------
    # Query information
    # ---------------------------------------------

    original_query = result.get(
        "query",
        request.query,
    )

    search_query = result.get(
        "search_query",
        original_query,
    )

    rewrite_count = result.get(
        "rewrite_count",
        0,
    )

    # ---------------------------------------------
    # Document information
    # ---------------------------------------------

    retrieved_documents = result.get(
        "retrieved_documents",
        [],
    )

    reranked_documents = result.get(
        "reranked_documents",
        [],
    )

    # ---------------------------------------------
    # Reranked document metadata
    # ---------------------------------------------

    reranked_results = []

    for index, item in enumerate(
        reranked_documents,
        start=1,
    ):

        document, score = item

        reranked_results.append(
            {
                "rank": index,
                "score": float(score),
                "file_name": document.metadata.get(
                    "file_name"
                ),
                "page": document.metadata.get(
                    "page"
                ),
                "chunk_id": document.metadata.get(
                    "chunk_id"
                ),
            }
        )

    # ---------------------------------------------
    # API response
    # ---------------------------------------------

    return {

        "question": original_query,

        "answer": result.get(
            "answer",
            "",
        ),

        "pipeline": {

            "retrieval": {

                "original_query": original_query,

                "search_query": search_query,

                "rewritten": (
                    search_query != original_query
                ),

                "rewrite_count": rewrite_count,
            },

            "documents": {

                "retrieved_count": len(
                    retrieved_documents
                ),

                "reranked_count": len(
                    reranked_documents
                ),

                "reranked": reranked_results,
            },

            "grading": {

                "relevant": result.get(
                    "is_relevant",
                    False,
                ),

                "reason": result.get(
                    "relevance_reason",
                    "",
                ),
            },
        },

        "sources": result.get(
            "sources",
            [],
        ),
    }