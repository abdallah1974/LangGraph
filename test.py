from app.loaders.docling_loader import (
    DoclingDocumentLoader,
)


file_path = "data/test.pdf"


loader = DoclingDocumentLoader(
    file_path=file_path,
    ocr_languages=["en","ar"],
)


documents = loader.load()


print("\n")
print("=" * 70)
print("FINAL DOCUMENTS")
print("=" * 70)


for index, document in enumerate(
    documents
):

    print(
        f"\nDOCUMENT {index}"
    )

    print("-" * 70)

    print(
        document.page_content[:1000]
    )

    print("\nMETADATA:")

    print(
        document.metadata
    )