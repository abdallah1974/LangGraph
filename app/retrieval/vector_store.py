from pathlib import Path
from typing import List, Optional

from langchain_core.documents import Document
from langchain_chroma import Chroma

from app.ingestion.embeddings import get_embedding_service


class VectorStoreService:

    def __init__(
        self,
        persist_directory: str = "data/chroma",
        collection_name: str = "documents",
        parent_collection_name: str = "parents",
    ):

        print("Initializing Chroma vector stores...")

        # ============================================================
        # PERSIST DIRECTORY
        # ============================================================

        self.persist_directory = Path(
            persist_directory
        )

        self.persist_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        # ============================================================
        # EMBEDDING SERVICE
        # ============================================================

        self.embedding_service = (
            get_embedding_service()
        )

        embeddings = (
            self.embedding_service.get_embeddings()
        )

        # ============================================================
        # CHILD VECTOR STORE
        # ============================================================
        # Contains child chunks.
        #
        # Similarity search is performed against this collection.
        # ============================================================

        print(
            f"Initializing child collection: "
            f"{collection_name}"
        )

        self.vector_store = Chroma(
            collection_name=collection_name,

            embedding_function=embeddings,

            persist_directory=str(
                self.persist_directory
            ),
        )

        # ============================================================
        # PARENT VECTOR STORE
        # ============================================================
        # Stores parent documents.
        #
        # Parents are NOT searched semantically.
        # They are retrieved directly using parent_id.
        # ============================================================

        print(
            f"Initializing parent collection: "
            f"{parent_collection_name}"
        )

        self.parent_store = Chroma(
            collection_name=parent_collection_name,

            embedding_function=embeddings,

            persist_directory=str(
                self.persist_directory
            ),
        )

        print("Chroma vector stores ready.")

    # ============================================================
    # ADD CHILD DOCUMENTS
    # ============================================================

    def add_documents(
        self,
        documents: List[Document],
    ):

        if not documents:
            return

        ids = []

        for document in documents:

            child_id = document.metadata.get(
                "child_id"
            )

            if child_id:
                ids.append(child_id)

        # If every document has a child_id,
        # explicitly use those IDs.
        if len(ids) == len(documents):

            self.vector_store.add_documents(
                documents=documents,
                ids=ids,
            )

        else:

            self.vector_store.add_documents(
                documents
            )

    # ============================================================
    # ADD PARENT DOCUMENTS
    # ============================================================

    def add_parents(
        self,
        parents: List[Document],
    ):

        if not parents:
            return

        ids = []

        for parent in parents:

            parent_id = parent.metadata.get(
                "parent_id"
            )

            if parent_id:
                ids.append(parent_id)

        # Every parent should have a parent_id.
        if len(ids) != len(parents):

            raise ValueError(
                "Every parent document must "
                "have a 'parent_id' in metadata."
            )

        self.parent_store.add_documents(
            documents=parents,
            ids=ids,
        )

    # ============================================================
    # SIMILARITY SEARCH — CHILDREN
    # ============================================================

    def similarity_search(
        self,
        query: str,
        k: int = 5,
    ) -> List[Document]:

        return self.vector_store.similarity_search(
            query=query,
            k=k,
        )

    # ============================================================
    # SIMILARITY SEARCH WITH SCORE — CHILDREN
    # ============================================================

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5,
    ):

        return (
            self.vector_store
            .similarity_search_with_score(
                query=query,
                k=k,
            )
        )

    # ============================================================
    # GET PARENT BY ID
    # ============================================================

    def get_parent(
        self,
        parent_id: str,
    ) -> Optional[Document]:

        if not parent_id:
            return None

        result = self.parent_store.get(
            ids=[parent_id],
            include=[
                "documents",
                "metadatas",
            ],
        )

        documents = result.get(
            "documents",
            [],
        )

        metadatas = result.get(
            "metadatas",
            [],
        )

        if not documents:
            return None

        metadata = {}

        if metadatas:
            metadata = metadatas[0] or {}

        return Document(
            page_content=documents[0],
            metadata=metadata,
        )

    # ============================================================
    # GET MULTIPLE PARENTS BY IDS
    # ============================================================

    def get_parents(
        self,
        parent_ids: List[str],
    ) -> List[Document]:

        if not parent_ids:
            return []

        # Remove duplicates while preserving order
        unique_ids = list(
            dict.fromkeys(parent_ids)
        )

        result = self.parent_store.get(
            ids=unique_ids,
            include=[
                "documents",
                "metadatas",
            ],
        )

        documents = result.get(
            "documents",
            [],
        )

        metadatas = result.get(
            "metadatas",
            [],
        )

        parents = []

        for index, content in enumerate(
            documents
        ):

            metadata = {}

            if index < len(metadatas):
                metadata = (
                    metadatas[index] or {}
                )

            parents.append(
                Document(
                    page_content=content,
                    metadata=metadata,
                )
            )

        return parents

    # ============================================================
    # DELETE CHILD COLLECTION
    # ============================================================

    def delete_collection(self):

        self.vector_store.delete_collection()

    # ============================================================
    # DELETE PARENT COLLECTION
    # ============================================================

    def delete_parent_collection(self):

        self.parent_store.delete_collection()

    # ============================================================
    # CHILD COLLECTION COUNT
    # ============================================================

    def count(self) -> int:

        collection = (
            self.vector_store._collection
        )

        return collection.count()

    # ============================================================
    # PARENT COLLECTION COUNT
    # ============================================================

    def parent_count(self) -> int:

        collection = (
            self.parent_store._collection
        )

        return collection.count()