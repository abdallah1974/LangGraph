from pathlib import Path
<<<<<<< Updated upstream
from typing import List
=======
from typing import List, Optional, Tuple
>>>>>>> Stashed changes

from langchain_core.documents import Document

<<<<<<< Updated upstream
from app.ingestion.embeddings import EmbeddingService
=======
from langchain_qdrant import (
    QdrantVectorStore,
    RetrievalMode,
    FastEmbedSparse,
)

from qdrant_client import QdrantClient

from qdrant_client.models import (
    Distance,
    VectorParams,
    SparseVectorParams,
)

from app.ingestion.embeddings import (
    get_embedding_service,
)
>>>>>>> Stashed changes


class VectorStoreService:

    def __init__(
        self,
<<<<<<< Updated upstream
        persist_directory: str = "data/chroma"
=======
        persist_directory: str = "data/qdrant",
        collection_name: str = "documents",
        parent_collection_name: str = "parents",
>>>>>>> Stashed changes
    ):
        self.persist_directory = Path(persist_directory)

<<<<<<< Updated upstream
        self.embedding_service = EmbeddingService()

        self.vector_store = Chroma(
            collection_name="documents",
            embedding_function=self.embedding_service.get_embeddings(),
            persist_directory=str(self.persist_directory),
        )

    def add_documents(self, documents: List[Document]):
        self.vector_store.add_documents(documents)
=======
        print(
            "\n=================================================="
        )

        print(
            "Initializing Qdrant vector stores..."
        )

        print(
            "=================================================="
        )

        # ============================================================
        # CONFIGURATION
        # ============================================================

        self.persist_directory = Path(
            persist_directory
        )

        self.persist_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        self.collection_name = (
            collection_name
        )

        self.parent_collection_name = (
            parent_collection_name
        )

        # ============================================================
        # QDRANT CLIENT
        # ============================================================

        print(
            f"Qdrant path: "
            f"{self.persist_directory}"
        )

        self.client = QdrantClient(
            path=str(
                self.persist_directory
            )
        )

        # ============================================================
        # DENSE EMBEDDINGS
        # ============================================================

        print(
            "\nLoading dense embedding service..."
        )

        self.embedding_service = (
            get_embedding_service()
        )

        self.embeddings = (
            self.embedding_service
            .get_embeddings()
        )

        print(
            "Dense embedding service ready."
        )

        # ============================================================
        # GET DENSE VECTOR SIZE
        # ============================================================

        print(
            "\nDetecting dense embedding dimension..."
        )

        test_embedding = (
            self.embeddings.embed_query(
                "test"
            )
        )

        self.embedding_dimension = len(
            test_embedding
        )

        print(
            f"Dense vector dimension:"
            f" {self.embedding_dimension}"
        )

        # ============================================================
        # SPARSE EMBEDDINGS
        # ============================================================

        print(
            "\nInitializing BM25 sparse embeddings..."
        )

        self.sparse_embeddings = (
            FastEmbedSparse(
                model_name="Qdrant/bm25"
            )
        )

        print(
            "BM25 sparse embeddings ready."
        )

        # ============================================================
        # CREATE CHILD COLLECTION
        # ============================================================

        self._create_child_collection()

        # ============================================================
        # CREATE PARENT COLLECTION
        # ============================================================

        self._create_parent_collection()

        # ============================================================
        # CHILD VECTOR STORE
        # ============================================================

        print(
            "\nInitializing child Qdrant vector store..."
        )

        self.vector_store = (
            QdrantVectorStore(
                client=self.client,

                collection_name=
                    self.collection_name,

                embedding=self.embeddings,

                sparse_embedding=
                    self.sparse_embeddings,

                retrieval_mode=
                    RetrievalMode.HYBRID,

                vector_name="dense",

                sparse_vector_name="sparse",
            )
        )

        # ============================================================
        # PARENT VECTOR STORE
        # ============================================================

        print(
            "\nInitializing parent Qdrant vector store..."
        )

        self.parent_store = (
            QdrantVectorStore(
                client=self.client,

                collection_name=
                    self.parent_collection_name,

                embedding=self.embeddings,

                retrieval_mode=
                    RetrievalMode.DENSE,

                vector_name="dense",
            )
        )

        print(
            "\n=================================================="
        )

        print(
            "Qdrant vector stores ready."
        )

        print(
            "Child retrieval: HYBRID"
        )

        print(
            "Dense: multilingual embedding"
        )

        print(
            "Sparse: BM25"
        )

        print(
            "Parents: direct ID lookup"
        )

        print(
            "=================================================="
        )

    # ================================================================
    # CREATE CHILD COLLECTION
    # ================================================================

    def _create_child_collection(self):

        if self.client.collection_exists(
            self.collection_name
        ):

            print(
                f"\nChild collection already exists:"
                f" {self.collection_name}"
            )

            return

        print(
            f"\nCreating child collection:"
            f" {self.collection_name}"
        )

        # ============================================================
        # HYBRID COLLECTION
        # ============================================================

        self.client.create_collection(

            collection_name=
                self.collection_name,

            vectors_config={
                "dense":
                    VectorParams(

                        size=
                            self.embedding_dimension,

                        distance=
                            Distance.COSINE,
                    )
            },

            sparse_vectors_config={
                "sparse":
                    SparseVectorParams()
            },
        )

        print(
            "Child collection created."
        )

        print(
            "  Dense vector : dense"
        )

        print(
            "  Sparse vector: sparse"
        )

    # ================================================================
    # CREATE PARENT COLLECTION
    # ================================================================

    def _create_parent_collection(self):

        if self.client.collection_exists(
            self.parent_collection_name
        ):

            print(
                f"\nParent collection already exists:"
                f" {self.parent_collection_name}"
            )

            return

        print(
            f"\nCreating parent collection:"
            f" {self.parent_collection_name}"
        )

        # ============================================================
        # DENSE ONLY
        # ============================================================

        self.client.create_collection(

            collection_name=
                self.parent_collection_name,

            vectors_config={
                "dense":
                    VectorParams(

                        size=
                            self.embedding_dimension,

                        distance=
                            Distance.COSINE,
                    )
            },
        )

        print(
            "Parent collection created."
        )

    # ================================================================
    # ADD CHILD DOCUMENTS
    # ================================================================

    def add_documents(
        self,
        documents: List[Document],
    ):

        if not documents:

            return

        ids = []

        for document in documents:

            child_id = (
                document.metadata.get(
                    "child_id"
                )
            )

            if child_id:

                ids.append(
                    child_id
                )

        print(
            f"\nAdding "
            f"{len(documents)} child documents..."
        )

        # ============================================================
        # EXPLICIT IDS
        # ============================================================

        if len(ids) == len(documents):

            self.vector_store.add_documents(
                documents=documents,
                ids=ids,
            )

        else:

            print(
                "WARNING:"
                " Some documents do not have child_id."
            )

            self.vector_store.add_documents(
                documents
            )

        print(
            "Child documents added successfully."
        )

    # ================================================================
    # ADD PARENT DOCUMENTS
    # ================================================================

    def add_parents(
        self,
        parents: List[Document],
    ):

        if not parents:

            return

        ids = []

        for parent in parents:

            parent_id = (
                parent.metadata.get(
                    "parent_id"
                )
            )

            if not parent_id:

                raise ValueError(
                    "Every parent document must "
                    "have a 'parent_id'."
                )

            ids.append(
                parent_id
            )

        print(
            f"\nAdding "
            f"{len(parents)} parent documents..."
        )

        self.parent_store.add_documents(
            documents=parents,
            ids=ids,
        )

        print(
            "Parent documents added successfully."
        )

    # ================================================================
    # HYBRID SEARCH
    # ================================================================
>>>>>>> Stashed changes

    def similarity_search(
        self,
        query: str,
        k: int = 5
    ) -> List[Document]:

<<<<<<< Updated upstream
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
=======
        if not query:

            return []

        results = (
            self.vector_store
            .similarity_search(
                query=query,
                k=k,
            )
        )

        return results

    # ================================================================
    # HYBRID SEARCH WITH SCORE
    # ================================================================

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 5,
    ) -> List[
        Tuple[Document, float]
    ]:

        if not query:

            return []

        results = (
            self.vector_store
            .similarity_search_with_score(
                query=query,
                k=k,
            )
        )

        return results

    # ================================================================
    # GET PARENT
    # ================================================================

    def get_parent(
        self,
        parent_id: str,
    ) -> Optional[Document]:

        if not parent_id:

            return None

        points = (
            self.client.retrieve(

                collection_name=
                    self.parent_collection_name,

                ids=[
                    parent_id
                ],

                with_payload=True,

                with_vectors=False,
            )
        )

        if not points:

            return None

        point = points[0]

        payload = (
            point.payload
            or {}
        )

        page_content = (
            payload.get(
                "page_content"
            )
            or payload.get(
                "text"
            )
            or ""
        )

        metadata = (
            payload.get(
                "metadata",
                {}
            )
            or {}
        )

        return Document(
            page_content=
                page_content,

            metadata=
                metadata,
        )

    # ================================================================
    # GET MULTIPLE PARENTS
    # ================================================================

    def get_parents(
        self,
        parent_ids: List[str],
    ) -> List[Document]:

        if not parent_ids:

            return []

        unique_ids = list(
            dict.fromkeys(
                parent_ids
            )
        )

        points = (
            self.client.retrieve(

                collection_name=
                    self.parent_collection_name,

                ids=unique_ids,

                with_payload=True,

                with_vectors=False,
            )
        )

        points_by_id = {
            str(point.id): point
            for point in points
        }

        parents = []

        for parent_id in unique_ids:

            point = (
                points_by_id.get(
                    str(parent_id)
                )
            )

            if point is None:

                continue

            payload = (
                point.payload
                or {}
            )

            page_content = (
                payload.get(
                    "page_content"
                )
                or payload.get(
                    "text"
                )
                or ""
            )

            metadata = (
                payload.get(
                    "metadata",
                    {}
                )
                or {}
            )

            parents.append(
                Document(
                    page_content=
                        page_content,

                    metadata=
                        metadata,
                )
            )

        return parents

    # ================================================================
    # DELETE CHILD COLLECTION
    # ================================================================

    def delete_collection(self):

        if self.client.collection_exists(
            self.collection_name
        ):

            print(
                f"\nDeleting child collection:"
                f" {self.collection_name}"
            )

            self.client.delete_collection(
                self.collection_name
            )

            print(
                "Child collection deleted."
            )

    # ================================================================
    # DELETE PARENT COLLECTION
    # ================================================================

    def delete_parent_collection(self):

        if self.client.collection_exists(
            self.parent_collection_name
        ):

            print(
                f"\nDeleting parent collection:"
                f" {self.parent_collection_name}"
            )

            self.client.delete_collection(
                self.parent_collection_name
            )

            print(
                "Parent collection deleted."
            )

    # ================================================================
    # CHILD COUNT
    # ================================================================

    def count(self) -> int:

        if not self.client.collection_exists(
            self.collection_name
        ):

            return 0

        info = (
            self.client.get_collection(
                self.collection_name
            )
        )

        return (
            info.points_count
            or 0
        )

    # ================================================================
    # PARENT COUNT
    # ================================================================

    def parent_count(self) -> int:

        if not self.client.collection_exists(
            self.parent_collection_name
        ):

            return 0

        info = (
            self.client.get_collection(
                self.parent_collection_name
            )
        )

        return (
            info.points_count
            or 0
        )

    # ================================================================
    # CLOSE
    # ================================================================

    def close(self):

        if self.client:

            try:

                self.client.close()

            except Exception:

                pass
>>>>>>> Stashed changes
