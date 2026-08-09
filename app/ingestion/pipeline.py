from typing import List

from langchain_core.documents import Document

from app.loaders.factory import LoaderFactory
from app.ingestion.chunker import SemanticChunkingService
from app.retrieval.vector_store import VectorStoreService


class IngestionPipeline:

    def __init__(self):

        self.chunker = SemanticChunkingService()
        self.vector_store = VectorStoreService()

    def ingest(self, file_path: str) -> dict:

        # 1. Load document
        loader = LoaderFactory.get_loader(file_path)

        documents = loader.load()

        # 2. Semantic chunking
        chunks = self.chunker.split(documents)

        # 3. Store chunks
        self.vector_store.add_documents(chunks)

        return {
            "file": file_path,
            "documents": len(documents),
            "chunks": len(chunks),
        }