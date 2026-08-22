from typing import List, Tuple
from uuid import uuid4

from langchain_core.documents import Document

from langchain_experimental.text_splitter import (
    SemanticChunker,
)

from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
)

from app.ingestion.embeddings import (
    get_embedding_service,
)


class ParentChildChunkingService:

    def __init__(self):

        # ============================================================
        # EMBEDDINGS
        # ============================================================

        self.embedding_service = (
            get_embedding_service()
        )

        self.embeddings = (
            self.embedding_service
            .get_embeddings()
        )

        # ============================================================
        # PARENT CHUNKER
        # ============================================================

        self.parent_splitter = (
            SemanticChunker(
                self.embeddings,

                breakpoint_threshold_type=
                    "percentile",

                breakpoint_threshold_amount=
                    40,
            )
        )

        # ============================================================
        # CHILD CHUNKER
        # ============================================================

        self.child_splitter = (
            RecursiveCharacterTextSplitter(

                chunk_size=400,

                chunk_overlap=80,

                separators=[
                    "\n\n",
                    "\n",
                    ". ",
                    " ",
                    "",
                ],
            )
        )

    # ================================================================
    # CLEAN METADATA
    # ================================================================

    def _clean_metadata(
        self,
        metadata: dict,
    ) -> dict:

        allowed_keys = {

            "file_name",
            "file_type",

            "page",

            "parent_id",
            "child_id",

            "parent_index",
            "child_index",

            "chunk_type",

            "image_index",
            "source",
            "caption",
        }

        cleaned = {}

        for key in allowed_keys:

            value = metadata.get(
                key
            )

            if value is None:
                continue

            if isinstance(
                value,
                (
                    str,
                    int,
                    float,
                    bool,
                ),
            ):

                cleaned[key] = value

            else:

                cleaned[key] = str(
                    value
                )

        return cleaned

    # ================================================================
    # SPLIT
    # ================================================================

    def split(
        self,
        documents: List[Document],
    ) -> Tuple[
        List[Document],
        List[Document],
    ]:

        parent_documents = []

        child_documents = []

        if not documents:

            return (
                parent_documents,
                child_documents,
            )

        # ============================================================
        # CREATE PARENTS
        # ============================================================

        parents = (
            self.parent_splitter
            .split_documents(
                documents
            )
        )

        # ============================================================
        # PROCESS PARENTS
        # ============================================================

        for parent_index, parent in enumerate(
            parents
        ):

            # --------------------------------------------------------
            # Parent ID
            # --------------------------------------------------------

            parent_id = str(
                uuid4()
            )

            # --------------------------------------------------------
            # Clean metadata
            # --------------------------------------------------------

            parent.metadata = (
                self._clean_metadata(
                    parent.metadata
                )
            )

            # --------------------------------------------------------
            # Parent metadata
            # --------------------------------------------------------

            parent.metadata.update({

                "parent_id":
                    parent_id,

                "parent_index":
                    parent_index,

                "chunk_type":
                    "parent",
            })

            # --------------------------------------------------------
            # Store parent
            # --------------------------------------------------------

            parent_documents.append(
                parent
            )

            # ========================================================
            # CREATE CHILDREN
            # ========================================================

            children = (
                self.child_splitter
                .create_documents(

                    texts=[
                        parent.page_content
                    ],

                    metadatas=[
                        self._clean_metadata(
                            parent.metadata
                        )
                    ],
                )
            )

            # ========================================================
            # CHILD METADATA
            # ========================================================

            for child_index, child in enumerate(
                children
            ):

                child_id = str(
                    uuid4()
                )

                child.metadata = (
                    self._clean_metadata(
                        child.metadata
                    )
                )

                child.metadata.update({

                    "parent_id":
                        parent_id,

                    "child_id":
                        child_id,

                    "parent_index":
                        parent_index,

                    "child_index":
                        child_index,

                    "chunk_type":
                        "child",
                })

                child_documents.append(
                    child
                )

        return (
            parent_documents,
            child_documents,
        )