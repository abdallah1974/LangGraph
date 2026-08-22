from functools import lru_cache

from app.retrieval.vector_store import VectorStoreService
from app.retrieval.reranker import RerankerService
from app.services.document_service import DocumentService
from app.services.retrieval_service import RetrievalService


# ============================================================
# APP-WIDE SINGLETONS
# ============================================================
#
# Previously, each router (documents.py, retrieval.py,
# reranking.py) instantiated its own DocumentService /
# RetrievalService at import time, and each of those created
# its own VectorStoreService — meaning up to 3 separate Chroma
# client connections to the same "data/chroma" directory, plus
# a 4th one lazily created inside the LangGraph nodes.
#
# These cached factories ensure there is exactly ONE
# VectorStoreService (and one RerankerService) shared by the
# FastAPI routes AND the LangGraph nodes.
# ============================================================

@lru_cache(maxsize=1)
def get_vector_store_service() -> VectorStoreService:

    return VectorStoreService()


@lru_cache(maxsize=1)
def get_reranker_service() -> RerankerService:

    return RerankerService()


@lru_cache(maxsize=1)
def get_document_service() -> DocumentService:

    return DocumentService(
        vector_store=get_vector_store_service(),
    )


@lru_cache(maxsize=1)
def get_retrieval_service() -> RetrievalService:

    return RetrievalService(
        vector_store=get_vector_store_service(),
        reranker=get_reranker_service(),
    )
