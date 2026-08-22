from pathlib import Path
from typing import Optional

from app.loaders.docling_loader import (
    DoclingDocumentLoader,
)

from app.loaders.langchain_loader import (
    LangChainDocumentLoader,
)

from app.ingestion.chunker import (
    ParentChildChunkingService,
)

from app.retrieval.vector_store import (
    VectorStoreService,
)


class IngestionPipeline:

    def __init__(
        self,
        vector_store: Optional[VectorStoreService] = None,
    ):

        self.chunker = (
            ParentChildChunkingService()
        )

        # Accept an injected, shared VectorStoreService so the whole
        # app talks to ONE Chroma client instead of each service
        # opening its own connection to the same persist directory.
        self.vector_store = (
            vector_store
            if vector_store is not None
            else VectorStoreService()
        )

    # ================================================================
    # DOCUMENT LOADER
    # ================================================================

    def _load_document(
        self,
        file_path: str,
    ):

        extension = (
            Path(file_path)
            .suffix
            .lower()
        )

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

        if extension in docling_formats:

            loader = DoclingDocumentLoader(
                file_path,
                ocr_languages=["en","ar"],
            )

        # ============================================================
        # LANGCHAIN
        # ============================================================

        else:

            loader = LangChainDocumentLoader(
                file_path
            )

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

        return {

            "file":
                file_path,

            "documents":
                len(documents),

            "parents":
                len(parents),

            "children":
                len(children),
        }