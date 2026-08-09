from pathlib import Path
from typing import List

from langchain_core.documents import Document
from langchain_chroma import Chroma

from app.ingestion.embeddings import EmbeddingService


class VectorStoreService:

    def __init__(
        self,
        persist_directory: str = "data/chroma"
    ):
        self.persist_directory = Path(persist_directory)

        self.embedding_service = EmbeddingService()

        self.vector_store = Chroma(
            collection_name="documents",
            embedding_function=self.embedding_service.get_embeddings(),
            persist_directory=str(self.persist_directory),
        )

    def add_documents(self, documents: List[Document]):
        self.vector_store.add_documents(documents)

    def similarity_search(
        self,
        query: str,
        k: int = 5
    ) -> List[Document]:

        return self.vector_store.similarity_search(
            query,
            k=k
        )

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5
    ):

        return self.vector_store.similarity_search_with_score(
            query,
            k=k
        )