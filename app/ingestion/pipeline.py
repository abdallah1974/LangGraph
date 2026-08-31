from typing import List

from langchain_core.documents import Document

<<<<<<< Updated upstream
from app.loaders.factory import LoaderFactory
from app.ingestion.chunker import SemanticChunkingService
from app.retrieval.vector_store import VectorStoreService
=======


from app.ingestion.chunker import (
    ParentChildChunkingService,
)

from app.retrieval.vector_store import (
    VectorStoreService,
)
>>>>>>> Stashed changes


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

<<<<<<< Updated upstream
        # 3. Store chunks
        self.vector_store.add_documents(chunks)
=======
        # ============================================================
        # DOCLING FORMATS
        # ============================================================

        docling_formats = {

            ".pdf",
            ".docx",
            ".pptx",
            ".xlsx",

            ".html",
            ".htm",

            ".png",
            ".jpg",
            ".jpeg",
            ".tiff",
            ".bmp",
            ".webp",

            ".md",
        }

        # ============================================================
        # DOCLING
        # ============================================================

        
        loader = DoclingDocumentLoader(
            file_path,
            ocr_languages=["en","ar"],
        )

        # ============================================================
        # LANGCHAIN
        # ============================================================

        
        return loader.load()

    # ================================================================
    # INGEST
    # ================================================================

    def ingest(
        self,
        file_path: str,
    ) -> dict:

        # ============================================================
        # 1. LOAD
        # ============================================================

        documents = self._load_document(
            file_path
        )

        print(
            f"\nLoaded "
            f"{len(documents)} documents"
        )

        # ============================================================
        # 2. PARENT / CHILD CHUNKING
        # ============================================================

        parents, children = (
            self.chunker.split(
                documents
            )
        )

        print(
            f"Created "
            f"{len(parents)} parent chunks"
        )

        print(
            f"Created "
            f"{len(children)} child chunks"
        )

        # ============================================================
        # 3. STORE PARENTS
        # ============================================================

        self.vector_store.add_parents(
            parents
        )

        print(
            f"Stored "
            f"{len(parents)} parent chunks"
        )

        # ============================================================
        # 4. STORE CHILDREN
        # ============================================================

        self.vector_store.add_documents(
            children
        )

        print(
            f"Stored "
            f"{len(children)} child chunks"
        )

        # ============================================================
        # 5. RETURN
        # ============================================================
>>>>>>> Stashed changes

        return {
            "file": file_path,
            "documents": len(documents),
            "chunks": len(chunks),
        }