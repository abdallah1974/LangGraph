from pathlib import Path
from typing import List, Tuple

from langchain_core.documents import Document

from langchain_qdrant import (
    QdrantVectorStore,
    RetrievalMode,
    FastEmbedSparse,
)

from qdrant_client import QdrantClient

from app.ingestion.embeddings import (
    get_embedding_service,
)


# ================================================================
# CONFIGURATION
# ================================================================

QDRANT_PATH = "data/qdrant"

CHILD_COLLECTION = "documents"

PARENT_COLLECTION = "parents"

OUTPUT_DIR = Path(
    "qdrant_retrieval_test_output"
)

TOP_K = 5


# ================================================================
# INITIALIZE QDRANT
# ================================================================

def initialize_qdrant():

    print("\n" + "=" * 70)
    print("INITIALIZING QDRANT")
    print("=" * 70)

    # ============================================================
    # CLIENT
    # ============================================================

    client = QdrantClient(
        path=QDRANT_PATH
    )

    print(
        f"\nQdrant path:"
        f" {QDRANT_PATH}"
    )

    # ============================================================
    # SHOW COLLECTIONS
    # ============================================================

    collections = (
        client.get_collections()
    )

    print("\nCollections:")

    for collection in (
        collections.collections
    ):

        print(
            f"  - {collection.name}"
        )

    # ============================================================
    # CHECK CHILD COLLECTION
    # ============================================================

    if not client.collection_exists(
        CHILD_COLLECTION
    ):

        raise ValueError(
            f"\nCollection "
            f"'{CHILD_COLLECTION}' "
            f"does not exist."
        )

    # ============================================================
    # CHECK PARENT COLLECTION
    # ============================================================

    if not client.collection_exists(
        PARENT_COLLECTION
    ):

        print(
            f"\nWARNING:"
            f" Parent collection "
            f"'{PARENT_COLLECTION}' "
            f"does not exist."
        )

    # ============================================================
    # COUNTS
    # ============================================================

    child_info = (
        client.get_collection(
            CHILD_COLLECTION
        )
    )

    print(
        f"\nChild points:"
        f" {child_info.points_count}"
    )

    if client.collection_exists(
        PARENT_COLLECTION
    ):

        parent_info = (
            client.get_collection(
                PARENT_COLLECTION
            )
        )

        print(
            f"Parent points:"
            f" {parent_info.points_count}"
        )

    return client


# ================================================================
# INITIALIZE HYBRID VECTOR STORE
# ================================================================

def initialize_vector_store(
    client: QdrantClient,
):

    print("\n" + "=" * 70)
    print("INITIALIZING HYBRID SEARCH")
    print("=" * 70)

    # ============================================================
    # DENSE EMBEDDINGS
    # ============================================================

    print(
        "\nLoading dense embeddings..."
    )

    embedding_service = (
        get_embedding_service()
    )

    embeddings = (
        embedding_service
        .get_embeddings()
    )

    print(
        "Dense embeddings ready."
    )

    # ============================================================
    # SPARSE EMBEDDINGS
    # ============================================================

    print(
        "\nLoading BM25 sparse embeddings..."
    )

    sparse_embeddings = (
        FastEmbedSparse(
            model_name="Qdrant/bm25"
        )
    )

    print(
        "BM25 sparse embeddings ready."
    )

    # ============================================================
    # QDRANT HYBRID STORE
    # ============================================================

    vector_store = (
        QdrantVectorStore(
            client=client,

            collection_name=
                CHILD_COLLECTION,

            embedding=embeddings,

            sparse_embedding=
                sparse_embeddings,

            retrieval_mode=
                RetrievalMode.HYBRID,

            vector_name="dense",

            sparse_vector_name="sparse",
        )
    )

    print(
        "\nHybrid Qdrant vector store ready."
    )

    print(
        "Dense vector : dense"
    )

    print(
        "Sparse vector: sparse"
    )

    print(
        "Retrieval    : HYBRID"
    )

    return vector_store


# ================================================================
# HYBRID RETRIEVAL
# ================================================================

def run_retrieval(
    vector_store,
    query: str,
    k: int = TOP_K,
) -> List[
    Tuple[Document, float]
]:

    print("\n" + "=" * 70)
    print("HYBRID RETRIEVAL")
    print("=" * 70)

    print(
        f"\nQuery:"
        f"\n{query}"
    )

    print(
        f"\nTop K: {k}"
    )

    # ============================================================
    # SEARCH
    # ============================================================

    results = (
        vector_store
        .similarity_search_with_score(
            query=query,
            k=k,
        )
    )

    # ============================================================
    # PRINT RESULTS
    # ============================================================

    print(
        f"\nResults:"
        f" {len(results)}"
    )

    for index, (
        document,
        score,
    ) in enumerate(
        results,
        start=1,
    ):

        metadata = (
            document.metadata
            or {}
        )

        print(
            "\n" + "-" * 70
        )

        print(
            f"Result {index}"
        )

        print(
            "-" * 70
        )

        print(
            f"Score:"
            f" {score}"
        )

        print(
            f"Child ID:"
            f" {metadata.get('child_id')}"
        )

        print(
            f"Parent ID:"
            f" {metadata.get('parent_id')}"
        )

        print(
            f"Page:"
            f" {metadata.get('page')}"
        )

        print(
            f"Parent index:"
            f" {metadata.get('parent_index')}"
        )

        print(
            f"Child index:"
            f" {metadata.get('child_index')}"
        )

        print(
            "\nCONTENT:"
        )

        print(
            document.page_content
        )

    return results


# ================================================================
# GET PARENTS
# ================================================================

def get_parents(
    client: QdrantClient,
    results: List[
        Tuple[Document, float]
    ],
):

    parent_ids = []

    for document, _ in results:

        parent_id = (
            document.metadata.get(
                "parent_id"
            )
        )

        if parent_id:

            parent_ids.append(
                str(parent_id)
            )

    # ============================================================
    # REMOVE DUPLICATES
    # ============================================================

    parent_ids = list(
        dict.fromkeys(
            parent_ids
        )
    )

    if not parent_ids:

        return []

    # ============================================================
    # CHECK COLLECTION
    # ============================================================

    if not client.collection_exists(
        PARENT_COLLECTION
    ):

        return []

    # ============================================================
    # RETRIEVE
    # ============================================================

    points = (
        client.retrieve(
            collection_name=
                PARENT_COLLECTION,

            ids=parent_ids,

            with_payload=True,

            with_vectors=False,
        )
    )

    parents = []

    # ============================================================
    # CONVERT TO DOCUMENTS
    # ============================================================

    points_by_id = {
        str(point.id): point
        for point in points
    }

    for parent_id in parent_ids:

        point = (
            points_by_id.get(
                parent_id
            )
        )

        if point is None:

            continue

        payload = (
            point.payload
            or {}
        )

        # QdrantVectorStore normally stores
        # the document text and metadata
        # in the payload.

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
                "metadata"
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
# SAVE RESULTS
# ================================================================

def save_results(
    query: str,
    results: List[
        Tuple[Document, float]
    ],
    parents: List[Document],
):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_file = (
        OUTPUT_DIR
        / "retrieval_results.md"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:

        file.write(
            "# Qdrant Hybrid Retrieval Test\n\n"
        )

        file.write(
            f"**Query:** {query}\n\n"
        )

        file.write(
            f"**Results:** {len(results)}\n\n"
        )

        file.write(
            "---\n\n"
        )

        # ========================================================
        # CHILD RESULTS
        # ========================================================

        file.write(
            "# Retrieved Children\n\n"
        )

        for index, (
            document,
            score,
        ) in enumerate(
            results,
            start=1,
        ):

            metadata = (
                document.metadata
                or {}
            )

            file.write(
                f"## Result {index}\n\n"
            )

            file.write(
                f"**Score:** {score}\n\n"
            )

            file.write(
                f"**Child ID:** "
                f"{metadata.get('child_id')}\n\n"
            )

            file.write(
                f"**Parent ID:** "
                f"{metadata.get('parent_id')}\n\n"
            )

            file.write(
                f"**Page:** "
                f"{metadata.get('page')}\n\n"
            )

            file.write(
                f"**Parent Index:** "
                f"{metadata.get('parent_index')}\n\n"
            )

            file.write(
                f"**Child Index:** "
                f"{metadata.get('child_index')}\n\n"
            )

            file.write(
                "### Content\n\n"
            )

            file.write(
                document.page_content
            )

            file.write(
                "\n\n---\n\n"
            )

        # ========================================================
        # PARENTS
        # ========================================================

        file.write(
            "# Retrieved Parents\n\n"
        )

        for index, parent in enumerate(
            parents,
            start=1,
        ):

            metadata = (
                parent.metadata
                or {}
            )

            file.write(
                f"## Parent {index}\n\n"
            )

            file.write(
                f"**Parent ID:** "
                f"{metadata.get('parent_id')}\n\n"
            )

            file.write(
                f"**Page:** "
                f"{metadata.get('page')}\n\n"
            )

            file.write(
                "### Content\n\n"
            )

            file.write(
                parent.page_content
            )

            file.write(
                "\n\n---\n\n"
            )

    print(
        "\nResults saved to:"
        f"\n{output_file}"
    )


# ================================================================
# MAIN
# ================================================================

def main():

    print("\n" + "=" * 70)

    print(
        "QDRANT HYBRID RETRIEVAL TEST"
    )

    print("=" * 70)

    # ============================================================
    # INITIALIZE
    # ============================================================

    client = initialize_qdrant()

    vector_store = (
        initialize_vector_store(
            client
        )
    )

    # ============================================================
    # QUERY LOOP
    # ============================================================

    while True:

        print(
            "\n" + "=" * 70
        )

        query = input(
            "\nEnter query "
            "(or type 'exit'):\n> "
        ).strip()

        if query.lower() in {
            "exit",
            "quit",
            "q",
        }:

            break

        if not query:

            print(
                "Query cannot be empty."
            )

            continue

        # ========================================================
        # RETRIEVE CHILDREN
        # ========================================================

        results = run_retrieval(
            vector_store=
                vector_store,

            query=query,

            k=TOP_K,
        )

        # ========================================================
        # RETRIEVE PARENTS
        # ========================================================

        parents = get_parents(
            client=client,
            results=results,
        )

        print(
            "\n" + "=" * 70
        )

        print(
            "PARENT RETRIEVAL"
        )

        print(
            "=" * 70
        )

        print(
            f"\nUnique parents:"
            f" {len(parents)}"
        )

        for index, parent in enumerate(
            parents,
            start=1,
        ):

            metadata = (
                parent.metadata
                or {}
            )

            print(
                "\n" + "-" * 70
            )

            print(
                f"Parent {index}"
            )

            print(
                f"Parent ID:"
                f" {metadata.get('parent_id')}"
            )

            print(
                "\nCONTENT:"
            )

            print(
                parent.page_content
            )

        # ========================================================
        # SAVE
        # ========================================================

        save_results(
            query=query,
            results=results,
            parents=parents,
        )

    print(
        "\nQdrant retrieval test finished."
    )


# ================================================================
# ENTRY POINT
# ================================================================

if __name__ == "__main__":

    main()

