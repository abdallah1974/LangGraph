from typing import List

from langchain_core.documents import Document
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings


class SemanticChunkingService:

    def __init__(self):
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        self.splitter = SemanticChunker(
            self.embeddings,
            breakpoint_threshold_type="percentile",
            breakpoint_threshold_amount=60,
        )

<<<<<<< Updated upstream
    def split(self, documents: List[Document]) -> List[Document]:

        chunks = self.splitter.split_documents(documents)

        for index, chunk in enumerate(chunks):
            chunk.metadata["chunk_id"] = index

        return chunks
=======
        # ============================================================
        # PARENT CHUNKER
        # ============================================================
        # Recursive Character Splitter
        #
        # Parent chunks are created using normal text structure:
        #
        # paragraph
        #     ↓
        # newline
        #     ↓
        # sentence
        #     ↓
        # word
        #
        # ============================================================

        self.parent_splitter = (
            RecursiveCharacterTextSplitter(

                chunk_size=1000,

                chunk_overlap=150,

                separators=[
                    "\n\n",
                    "\n",
                    ". ",
                    " ",
                    "",
                ],
            )
        )

        # ============================================================
        # CHILD CHUNKER
        # ============================================================
        # Semantic Chunker
        #
        # Each parent is then split semantically.
        #
        # ============================================================

        self.child_splitter = (
            SemanticChunker(

                self.embeddings,

                breakpoint_threshold_type=
                    "percentile",

                breakpoint_threshold_amount=
                    40,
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
        # Recursive Character Splitter
        # ============================================================

        parents = (
            self.parent_splitter
            .split_documents(
                documents
            )
        )

        print(
            f"\nCreated "
            f"{len(parents)} parent chunks."
        )

        # ============================================================
        # PROCESS EACH PARENT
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
            # Semantic Chunker
            # ========================================================

            children = (
                self.child_splitter
                .split_documents(
                    [
                        parent
                    ]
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

        # ============================================================
        # SUMMARY
        # ============================================================

        print(
            f"Created "
            f"{len(child_documents)} child chunks."
        )

        return (
            parent_documents,
            child_documents,
        )
>>>>>>> Stashed changes
