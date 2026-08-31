<<<<<<< Updated upstream
from app.graph.graph import rag_graph


result = rag_graph.invoke(
    {
        "query": "Who won the FIFA World Cup in 1986?",
        "rewrite_count": 0,
    }
)


print("\nANSWER:")
print(result["answer"])
=======
from pathlib import Path

from app.loaders.docling_loader import DoclingDocumentLoader


def main():
>>>>>>> Stashed changes

    print("=" * 60)
    print("DOCLING LOADER TEST")
    print("=" * 60)

<<<<<<< Updated upstream
print("\nSOURCES:")

for source in result.get("sources", []):
    print(source)
=======
    # ------------------------------------------------------------
    # 1. ASK FOR FILE PATH
    # ------------------------------------------------------------

    file_path = input(
        "\nEnter the path of the file to test:\n> "
    ).strip().strip('"')

    file_path = Path(file_path)

    # ------------------------------------------------------------
    # 2. CHECK FILE
    # ------------------------------------------------------------

    if not file_path.exists():

        print(
            f"\nERROR: File does not exist:"
            f"\n{file_path}"
        )

        return

    if not file_path.is_file():

        print(
            f"\nERROR: This is not a file:"
            f"\n{file_path}"
        )

        return

    print(
        f"\nFile selected:"
        f"\n{file_path}"
    )

    # ------------------------------------------------------------
    # 3. CREATE DOCLING LOADER
    # ------------------------------------------------------------

    loader = DoclingDocumentLoader(
        file_path=str(file_path),

        # Markdown output directory
        output_dir="test_output",

        # OCR languages
        ocr_languages=[
            "en",
            "ar",
        ],
    )

    # ------------------------------------------------------------
    # 4. LOAD FILE
    # ------------------------------------------------------------

    print("\nStarting Docling...\n")

    documents = loader.load()

    # ------------------------------------------------------------
    # 5. DISPLAY RESULT
    # ------------------------------------------------------------

    print("\n" + "=" * 60)
    print("RESULT")
    print("=" * 60)

    print(
        f"\nLangChain documents returned: "
        f"{len(documents)}"
    )

    for index, document in enumerate(documents):

        print(
            f"\n--- Document {index + 1} ---"
        )

        print(
            f"Characters: "
            f"{len(document.page_content)}"
        )

        print(
            f"Metadata:"
        )

        print(
            document.metadata
        )

    # ------------------------------------------------------------
    # 6. PRINT MARKDOWN
    # ------------------------------------------------------------

    if documents:

        markdown = documents[0].page_content

        print("\n" + "=" * 60)
        print("EXTRACTED MARKDOWN")
        print("=" * 60)

        print(markdown)

    else:

        print(
            "\nNo documents were returned."
        )


if __name__ == "__main__":
    main()
>>>>>>> Stashed changes
