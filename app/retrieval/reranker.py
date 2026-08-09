from typing import List, Tuple

from langchain_core.documents import Document

from app.core.models import get_reranker_model


class RerankerService:

    def __init__(self):

        self.model = get_reranker_model()

    def rerank(
        self,
        query: str,
        documents: List[Document],
        top_k: int = 5,
    ) -> List[Tuple[Document, float]]:

        if not documents:
            return []

        pairs = [
            [query, document.page_content]
            for document in documents
        ]

        scores = self.model.predict(pairs)

        ranked_results = list(
            zip(documents, scores)
        )

        ranked_results.sort(
            key=lambda x: float(x[1]),
            reverse=True,
        )

        return ranked_results[:top_k]