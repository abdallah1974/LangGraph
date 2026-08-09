from typing import Any, TypedDict


class RAGState(TypedDict, total=False):

    # User input
    query: str

    # Query used for retrieval
    search_query: str

    # Rewrite information
    rewrite_count: int

    # Retrieval
    retrieved_documents: list[Any]

    # Reranking
    reranked_documents: list[Any]

    # Grading
    is_relevant: bool
    relevance_reason: str

    # Final response
    answer: str
    sources: list[dict]

    # Optional execution information
    error: str