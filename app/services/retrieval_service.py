from typing import Optional

from app.retrieval.vector_store import VectorStoreService
from app.retrieval.reranker import RerankerService


class RetrievalService:

    def __init__(
        self,
        vector_store: Optional[VectorStoreService] = None,
        reranker: Optional[RerankerService] = None,
    ):

        self.vector_store = (
            vector_store
            if vector_store is not None
            else VectorStoreService()
        )

        self.reranker = (
            reranker
            if reranker is not None
            else RerankerService()
        )

    # ============================================================
    # RETRIEVE
    # ============================================================
    # Search CHILD chunks only.
    #
    # This is used by:
    #
    # POST /retrieve
    #
    # ============================================================

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
    ):

        results = (
            self.vector_store
            .similarity_search_with_score(
                query=query,
                k=top_k,
            )
        )

        formatted_results = []

        for document, score in results:

            formatted_results.append({

                "content":
                    document.page_content,

                "metadata":
                    document.metadata,

                "score":
                    float(score),

            })

        return formatted_results

    # ============================================================
    # RERANK
    # ============================================================
    #
    # POST /rerank
    #
    # 1. Retrieve CHILDREN
    # 2. Rerank CHILDREN
    # 3. Extract parent_id
    # 4. Retrieve PARENTS
    # 5. Return PARENT content
    #
    # ============================================================

    def reranked_search(
        self,
        query: str,
        retrieve_k: int = 20,
        top_k: int = 5,
    ):

        # --------------------------------------------------------
        # STEP 1 — Retrieve CHILDREN
        # --------------------------------------------------------

        candidates = (
            self.vector_store.similarity_search(
                query=query,
                k=retrieve_k,
            )
        )

        if not candidates:
            return []

        # --------------------------------------------------------
        # STEP 2 — Rerank CHILDREN
        # --------------------------------------------------------

        reranked = self.reranker.rerank(
            query=query,
            documents=candidates,
            top_k=top_k,
        )

        if not reranked:
            return []

        # --------------------------------------------------------
        # STEP 3 — Extract parent IDs
        # --------------------------------------------------------

        parent_ids = []

        for child, score in reranked:

            parent_id = (
                child.metadata.get(
                    "parent_id"
                )
            )

            if parent_id:
                parent_ids.append(
                    parent_id
                )

        if not parent_ids:
            return []

        # --------------------------------------------------------
        # STEP 4 — Retrieve PARENTS
        # --------------------------------------------------------

        parents = (
            self.vector_store.get_parents(
                parent_ids
            )
        )

        # --------------------------------------------------------
        # STEP 5 — Create parent lookup
        # --------------------------------------------------------

        parent_map = {

            parent.metadata.get(
                "parent_id"
            ): parent

            for parent in parents

        }

        # --------------------------------------------------------
        # STEP 6 — Build final results
        # --------------------------------------------------------

        results = []

        seen_parent_ids = set()

        for child, score in reranked:

            parent_id = (
                child.metadata.get(
                    "parent_id"
                )
            )

            if not parent_id:
                continue

            # Don't return the same parent twice
            if parent_id in seen_parent_ids:
                continue

            parent = parent_map.get(
                parent_id
            )

            if parent is None:
                continue

            seen_parent_ids.add(
                parent_id
            )

            results.append({

                # Parent content
                "content":
                    parent.page_content,

                # Parent metadata
                "metadata":
                    parent.metadata,

                # Reranker score
                "rerank_score":
                    float(score),

                # Useful for tracing
                "parent_id":
                    parent_id,

                # The child that caused
                # this parent to be selected
                "matched_child":
                    child.page_content,

            })

        return results