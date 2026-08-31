from pathlib import Path
from typing import List, Tuple

from langchain_core.documents import Document

from app.retrieval.vector_store import (
    VectorStoreService,
)

from app.retrieval.reranker import (
    RerankerService,
)


# ================================================================
# CONFIGURATION
# ================================================================

OUTPUT_DIR = Path(
    "retrieval_test_output"
)

RETRIEVAL_K = 30

CROSS_ENCODER_K = 10

FINAL_K = 5


# ================================================================
# SAVE MARKDOWN
# ================================================================

def save_results(
    query: str,
    initial_results: List[Document],
    cross_results: List[Tuple[Document, float]],
    final_results: List[Tuple[Document, float]],
):
    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_file = (
        OUTPUT_DIR
        / "retrieval_reranking_test.md"
    )

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:

        # ========================================================
        # QUERY
        # ========================================================

        file.write(
            "# Retrieval + Reranking Test\n\n"
        )

        file.write(
            "## Query\n\n"
        )

        file.write(
            f"{query}\n\n"
        )

        # ========================================================
        # CONFIGURATION
        # ========================================================

        file.write(
            "## Configuration\n\n"
        )

        file.write(
            f"- Qdrant Hybrid Retrieval: "
            f"Top {RETRIEVAL_K}\n"
        )

        file.write(
            f"- Cross-Encoder: "
            f"Top {CROSS_ENCODER_K}\n"
        )

        file.write(
            f"- LLM Reranker: "
            f"Top {FINAL_K}\n\n"
        )

        # ========================================================
        # INITIAL QDRANT RESULTS
        # ========================================================

        file.write(
            "---\n\n"
        )

        file.write(
            "# 1. Qdrant Hybrid Retrieval\n\n"
        )

        file.write(
            f"Retrieved documents: "
            f"{len(initial_results)}\n\n"
        )

        for index, document in enumerate(
            initial_results
        ):

            file.write(
                f"## Result {index + 1}\n\n"
            )

            metadata = (
                document.metadata
                or {}
            )

            file.write(
                "### Metadata\n\n"
            )

            for key, value in metadata.items():

                file.write(
                    f"- **{key}:** {value}\n"
                )

            file.write(
                "\n### Content\n\n"
            )

            file.write(
                document.page_content
            )

            file.write(
                "\n\n"
            )

        # ========================================================
        # CROSS ENCODER RESULTS
        # ========================================================

        file.write(
            "---\n\n"
        )

        file.write(
            "# 2. Cross-Encoder Reranking\n\n"
        )

        file.write(
            f"Candidates: "
            f"{len(cross_results)}\n\n"
        )

        for index, (
            document,
            score,
        ) in enumerate(
            cross_results
        ):

            file.write(
                f"## Rank {index + 1}\n\n"
            )

            file.write(
                f"**Cross-Encoder Score:** "
                f"{float(score):.6f}\n\n"
            )

            metadata = (
                document.metadata
                or {}
            )

            file.write(
                "### Metadata\n\n"
            )

            for key, value in metadata.items():

                file.write(
                    f"- **{key}:** {value}\n"
                )

            file.write(
                "\n### Content\n\n"
            )

            file.write(
                document.page_content
            )

            file.write(
                "\n\n"
            )

        # ========================================================
        # FINAL LLM RESULTS
        # ========================================================

        file.write(
            "---\n\n"
        )

        file.write(
            "# 3. Final LLM Reranking\n\n"
        )

        file.write(
            f"Final results: "
            f"{len(final_results)}\n\n"
        )

        for index, (
            document,
            score,
        ) in enumerate(
            final_results
        ):

            file.write(
                f"## Final Rank {index + 1}\n\n"
            )

            file.write(
                f"**LLM Relevance Score:** "
                f"{float(score):.6f}\n\n"
            )

            metadata = (
                document.metadata
                or {}
            )

            file.write(
                "### Metadata\n\n"
            )

            for key, value in metadata.items():

                file.write(
                    f"- **{key}:** {value}\n"
                )

            file.write(
                "\n### Content\n\n"
            )

            file.write(
                document.page_content
            )

            file.write(
                "\n\n"
            )

    print(
        f"\nResults saved to:"
        f"\n{output_file}"
    )


# ================================================================
# PRINT DOCUMENT
# ================================================================

def print_document(
    document: Document,
):
    metadata = (
        document.metadata
        or {}
    )

    print(
        f"\nFile: "
        f"{metadata.get('file_name', 'N/A')}"
    )

    print(
        f"Page: "
        f"{metadata.get('page', 'N/A')}"
    )

    print(
        f"Parent ID: "
        f"{metadata.get('parent_id', 'N/A')}"
    )

    print(
        f"Child ID: "
        f"{metadata.get('child_id', 'N/A')}"
    )

    print(
        "\nContent:"
    )

    print(
        document.page_content[:500]
    )


# ================================================================
# MAIN
# ================================================================

def main():

    print(
        "\n"
        + "=" * 70
    )

    print(
        "QDRANT RETRIEVAL + HYBRID RERANKING TEST"
    )

    print(
        "=" * 70
    )

    # ============================================================
    # INITIALIZE VECTOR STORE
    # ============================================================

    print(
        "\nInitializing Vector Store..."
    )

    vector_store = (
        VectorStoreService()
    )

    print(
        f"Child documents in Qdrant: "
        f"{vector_store.count()}"
    )

    print(
        f"Parent documents in Qdrant: "
        f"{vector_store.parent_count()}"
    )

    # ============================================================
    # INITIALIZE RERANKER
    # ============================================================

    print(
        "\nInitializing Reranker..."
    )

    reranker = (
        RerankerService(
            cross_encoder_top_k=
                CROSS_ENCODER_K,

            final_top_k=
                FINAL_K,
        )
    )

    # ============================================================
    # QUERY LOOP
    # ============================================================

    while True:

        print(
            "\n"
            + "=" * 70
        )

        query = input(
            "\nEnter your query "
            "(or type 'exit'):\n> "
        ).strip()

        if query.lower() == "exit":
            break

        if not query:
            continue

        # ========================================================
        # STEP 1
        # QDRANT HYBRID RETRIEVAL
        # ========================================================

        print(
            "\n"
            + "=" * 70
        )

        print(
            "STEP 1 — QDRANT HYBRID RETRIEVAL"
        )

        print(
            "=" * 70
        )

        initial_results = (
            vector_store.similarity_search(
                query=query,
                k=RETRIEVAL_K,
            )
        )

        print(
            f"\nRetrieved:"
            f" {len(initial_results)} documents"
        )

        # ========================================================
        # PRINT INITIAL RESULTS
        # ========================================================

        for index, document in enumerate(
            initial_results
        ):

            print(
                f"\n[{index + 1}]"
            )

            print_document(
                document
            )

        if not initial_results:

            print(
                "\nNo documents retrieved."
            )

            continue

        # ========================================================
        # STEP 2 + STEP 3
        # CROSS ENCODER + LLM
        # ========================================================

        print(
            "\n"
            + "=" * 70
        )

        print(
            "STEP 2 + 3 — CROSS-ENCODER + LLM RERANKING"
        )

        print(
            "=" * 70
        )

        final_results = (
            reranker.rerank(
                query=query,

                documents=
                    initial_results,

                top_k=
                    FINAL_K,
            )
        )

        # ========================================================
        # FINAL RESULTS
        # ========================================================

        print(
            "\n"
            + "=" * 70
        )

        print(
            "FINAL RERANKED RESULTS"
        )

        print(
            "=" * 70
        )

        for index, (
            document,
            score,
        ) in enumerate(
            final_results
        ):

            print(
                f"\n"
                f"========== "
                f"FINAL #{index + 1} "
                f"=========="
            )

            print(
                f"Score: "
                f"{float(score):.6f}"
            )

            print_document(
                document
            )

        # ========================================================
        # SAVE RESULTS
        # ========================================================

        save_results(
            query=query,

            initial_results=
                initial_results,

            cross_results=(
                # The reranker currently does not expose
                # the intermediate cross-encoder results.
                # We calculate them here only for testing.
                reranker._cross_encoder_rerank(
                    query=query,
                    documents=initial_results,
                    top_k=CROSS_ENCODER_K,
                )
            ),

            final_results=
                final_results,
        )

    print(
        "\nExiting..."
    )


# ================================================================
# ENTRY POINT
# ================================================================

if __name__ == "__main__":

    main()

