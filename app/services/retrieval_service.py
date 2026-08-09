from app.retrieval.vector_store import VectorStoreService
from app.retrieval.reranker import RerankerService


class RetrievalService:

    def __init__(self):

        self.vector_store = VectorStoreService()
        self.reranker = RerankerService()

    def semantic_search(
        self,
        query: str,
        top_k: int = 5,
    ):

        results = self.vector_store.similarity_search_with_score(
            query=query,
            k=top_k,
        )

        formatted_results = []

        for document, score in results:

            formatted_results.append({
                "content": document.page_content,
                "metadata": document.metadata,
                "score": float(score),
            })

        return formatted_results

    def reranked_search(
        self,
        query: str,
        retrieve_k: int = 20,
        top_k: int = 5,
    ):

        # -----------------------------------------
        # Step 1: Semantic retrieval
        # -----------------------------------------

        candidates = self.vector_store.similarity_search(
            query=query,
            k=retrieve_k,
        )

        # -----------------------------------------
        # Step 2: Cross-encoder reranking
        # -----------------------------------------

        reranked = self.reranker.rerank(
            query=query,
            documents=candidates,
            top_k=top_k,
        )

        # -----------------------------------------
        # Step 3: Format response
        # -----------------------------------------

        results = []

        for document, score in reranked:

            results.append({
                "content": document.page_content,
                "metadata": document.metadata,
                "rerank_score": float(score),
            })

        return results