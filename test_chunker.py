from pathlib import Path

from langchain_core.documents import Document

from app.ingestion.chunker import (
    ParentChildChunkingService,
)


# ================================================================
# CONFIGURATION
# ================================================================

OUTPUT_DIR = Path(
    "chunk_test_output"
)


# ================================================================
# LOAD FILE
# ================================================================

def load_file(file_path: Path):

    print("\n" + "=" * 70)
    print("LOADING DOCUMENT")
    print("=" * 70)

    # ============================================================
    # USE DOCLING FOR THE DOCUMENT
    # ============================================================

    from app.loaders.docling_loader import (
        DoclingDocumentLoader,
    )

    loader = DoclingDocumentLoader(
        str(file_path)
    )

    documents = loader.load()

    print(
        f"\nDocuments loaded:"
        f" {len(documents)}"
    )

    return documents


# ================================================================
# SAVE TEST RESULT
# ================================================================

def save_result(
    input_file: Path,
    parents,
    children,
):

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_file = (
        OUTPUT_DIR
        / f"{input_file.stem}_chunks.md"
    )

    # ------------------------------------------------------------
    # Group children by parent
    # ------------------------------------------------------------

    children_by_parent = {}

    for child in children:

        parent_id = (
            child.metadata
            .get("parent_id")
        )

        if parent_id not in children_by_parent:

            children_by_parent[
                parent_id
            ] = []

        children_by_parent[
            parent_id
        ].append(
            child
        )

    # ------------------------------------------------------------
    # Write Markdown
    # ------------------------------------------------------------

    with output_file.open(
        "w",
        encoding="utf-8",
    ) as file:

        file.write(
            "# Chunking Test Result\n\n"
        )

        file.write(
            f"**Input:** "
            f"`{input_file.name}`\n\n"
        )

        file.write(
            f"**Parent chunks:** "
            f"{len(parents)}\n\n"
        )

        file.write(
            f"**Child chunks:** "
            f"{len(children)}\n\n"
        )

        file.write(
            "---\n\n"
        )

        # ========================================================
        # PARENTS
        # ========================================================

        for parent in parents:

            parent_id = (
                parent.metadata[
                    "parent_id"
                ]
            )

            parent_index = (
                parent.metadata[
                    "parent_index"
                ]
            )

            parent_children = (
                children_by_parent.get(
                    parent_id,
                    []
                )
            )

            file.write(
                f"# Parent "
                f"{parent_index + 1}\n\n"
            )

            file.write(
                f"**Parent ID:** "
                f"`{parent_id}`\n\n"
            )

            file.write(
                f"**Characters:** "
                f"{len(parent.page_content)}\n\n"
            )

            file.write(
                f"**Children:** "
                f"{len(parent_children)}\n\n"
            )

            file.write(
                "## Parent Content\n\n"
            )

            file.write(
                "```text\n"
            )

            file.write(
                parent.page_content
            )

            file.write(
                "\n```\n\n"
            )

            # ====================================================
            # CHILDREN
            # ====================================================

            file.write(
                "## Children\n\n"
            )

            for child in parent_children:

                child_index = (
                    child.metadata[
                        "child_index"
                    ]
                )

                child_id = (
                    child.metadata[
                        "child_id"
                    ]
                )

                file.write(
                    f"### Child "
                    f"{child_index + 1}\n\n"
                )

                file.write(
                    f"**Child ID:** "
                    f"`{child_id}`\n\n"
                )

                file.write(
                    f"**Characters:** "
                    f"{len(child.page_content)}\n\n"
                )

                file.write(
                    "```text\n"
                )

                file.write(
                    child.page_content
                )

                file.write(
                    "\n```\n\n"
                )

            file.write(
                "---\n\n"
            )

    print("\n" + "=" * 70)
    print("TEST RESULT SAVED")
    print("=" * 70)

    print(
        f"\nOutput:"
        f"\n{output_file}"
    )

    return output_file


# ================================================================
# MAIN
# ================================================================

def main():

    print("=" * 70)
    print("PARENT / CHILD CHUNKING TEST")
    print("=" * 70)

    # ------------------------------------------------------------
    # Input file
    # ------------------------------------------------------------

    file_path = input(
        "\nEnter file path:\n> "
    ).strip().strip('"')

    input_file = Path(
        file_path
    )

    # ------------------------------------------------------------
    # Validate
    # ------------------------------------------------------------

    if not input_file.exists():

        print(
            "\nERROR: File does not exist."
        )

        return

    if not input_file.is_file():

        print(
            "\nERROR: Path is not a file."
        )

        return

    # ------------------------------------------------------------
    # Load
    # ------------------------------------------------------------

    documents = load_file(
        input_file
    )

    # ------------------------------------------------------------
    # Chunk
    # ------------------------------------------------------------

    print("\n" + "=" * 70)
    print("RUNNING CHUNKER")
    print("=" * 70)

    chunker = (
        ParentChildChunkingService()
    )

    parents, children = (
        chunker.split(
            documents
        )
    )

    # ------------------------------------------------------------
    # Summary
    # ------------------------------------------------------------

    print("\n" + "=" * 70)
    print("CHUNKING SUMMARY")
    print("=" * 70)

    print(
        f"\nParent chunks:"
        f" {len(parents)}"
    )

    print(
        f"Child chunks:"
        f" {len(children)}"
    )

    # ------------------------------------------------------------
    # Save
    # ------------------------------------------------------------

    save_result(
        input_file,
        parents,
        children,
    )


# ================================================================
# ENTRY POINT
# ================================================================

if __name__ == "__main__":

    main()

