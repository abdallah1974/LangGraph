from functools import lru_cache
from pathlib import Path
from typing import List, Optional, Tuple

import numpy as np

from langchain_core.documents import Document

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    EasyOcrOptions,
    PdfPipelineOptions,
)
from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption,
)

from app.loaders.base import BaseLoader
from app.ingestion.ocr_service import get_ocr_service


class DoclingDocumentLoader(BaseLoader):

    def __init__(
        self,
        file_path: str,
        ocr_languages: Optional[List[str]] = None,
    ):

        super().__init__(file_path)

        # ============================================================
        # OCR LANGUAGES
        # ============================================================

        self.ocr_languages: Tuple[str, ...] = tuple(
            ocr_languages
            if ocr_languages
            else ["en"]
        )

        # ============================================================
        # EASY OCR (cached — see app.ingestion.ocr_service)
        # ============================================================
        # get_ocr_service() only initializes easyocr.Reader once per
        # language set and reuses it across every loader/upload,
        # instead of reloading OCR weights on every document.
        # ============================================================

        self.ocr_reader = get_ocr_service(
            self.ocr_languages
        ).reader

    # ================================================================
    # LOAD DOCUMENT
    # ================================================================

    def load(self) -> List[Document]:

        print(
            "\n=================================================="
        )

        print(
            f"Loading document: {self.file_path}"
        )

        print(
            "=================================================="
        )

        # ============================================================
        # 1. CREATE DOCLING CONVERTER
        # ============================================================

        converter = self._create_converter()

        # ============================================================
        # 2. CONVERT DOCUMENT
        # ============================================================

        print(
            "\nConverting document with Docling..."
        )

        result = converter.convert(
            str(self.file_path)
        )

        doc = result.document

        print(
            "Document converted successfully."
        )

        # ============================================================
        # 3. LANGCHAIN DOCUMENTS
        # ============================================================

        documents: List[Document] = []

        # ============================================================
        # 4. EXTRACT NORMAL DOCUMENT CONTENT
        # ============================================================

        markdown = doc.export_to_markdown()

        if markdown and markdown.strip():

            documents.append(
                Document(
                    page_content=markdown.strip(),

                    metadata={
                        "file_name":
                            self.file_path.name,

                        "file_type":
                            self.file_path
                            .suffix
                            .lower()
                            .replace(".", ""),

                        "chunk_type":
                            "text",

                        "source":
                            "docling",
                    },
                )
            )

        # ============================================================
        # 5. EXTRACT IMAGES
        # ============================================================

        ocr_documents = (
            self._extract_images_and_ocr(
                doc
            )
        )

        documents.extend(
            ocr_documents
        )

        # ============================================================
        # 6. SUMMARY
        # ============================================================

        print(
            "\n=================================================="
        )

        print(
            f"Total LangChain documents: "
            f"{len(documents)}"
        )

        print(
            f"Normal text documents: "
            f"{len(documents) - len(ocr_documents)}"
        )

        print(
            f"OCR documents: "
            f"{len(ocr_documents)}"
        )

        print(
            "=================================================="
        )

        return documents

    # ================================================================
    # CREATE DOCLING CONVERTER (cached — see module-level function)
    # ================================================================
    # Building a DocumentConverter loads Docling's own layout/table/
    # OCR pipeline models. Previously this happened on every single
    # upload. It's now cached per language set at module level, so
    # it's only built once per process.
    # ================================================================

    def _create_converter(self):

        return _build_converter(
            self.ocr_languages
        )

    # ================================================================
    # IMAGE EXTRACTION + OCR
    # ================================================================

    def _extract_images_and_ocr(
        self,
        doc,
    ) -> List[Document]:

        ocr_documents: List[Document] = []

        # ============================================================
        # GET PICTURES
        # ============================================================

        pictures = getattr(
            doc,
            "pictures",
            [],
        )

        print(
            f"\nImages detected: "
            f"{len(pictures)}"
        )

        if not pictures:

            print(
                "No PictureItems found."
            )

            return ocr_documents

        # ============================================================
        # PROCESS EACH IMAGE
        # ============================================================

        for index, picture in enumerate(
            pictures
        ):

            print(
                f"\nProcessing image "
                f"{index + 1}/{len(pictures)}..."
            )

            try:

                # ====================================================
                # EXTRACT PIL IMAGE
                # ====================================================

                image = picture.get_image(
                    doc
                )

                if image is None:

                    print(
                        "Could not extract image."
                    )

                    continue

                print(
                    f"Image extracted: "
                    f"{image.size}"
                )

                # ====================================================
                # PIL IMAGE → NUMPY ARRAY
                # ====================================================

                image_array = np.array(
                    image
                )

                print(
                    f"Image array shape: "
                    f"{image_array.shape}"
                )

                # ====================================================
                # EASY OCR
                # ====================================================

                results = (
                    self.ocr_reader.readtext(
                        image_array
                    )
                )

                # ====================================================
                # EXTRACT TEXT
                # ====================================================

                texts = []

                for result_item in results:

                    # EasyOCR returns:
                    #
                    # [
                    #     bounding_box,
                    #     detected_text,
                    #     confidence
                    # ]

                    if len(result_item) < 2:
                        continue

                    text = result_item[1]

                    if text:

                        text = text.strip()

                        if text:

                            texts.append(
                                text
                            )

                extracted_text = (
                    "\n".join(texts)
                    .strip()
                )

                # ====================================================
                # OCR RESULT
                # ====================================================

                if not extracted_text:

                    print(
                        "No text detected "
                        "inside image."
                    )

                    continue

                print(
                    "\n========== IMAGE OCR =========="
                )

                print(
                    extracted_text
                )

                print(
                    "==============================="
                )

                # ====================================================
                # METADATA
                # ====================================================

                metadata = {

                    "file_name":
                        self.file_path.name,

                    "file_type":
                        self.file_path
                        .suffix
                        .lower()
                        .replace(".", ""),

                    "chunk_type":
                        "image_ocr",

                    "image_index":
                        index,

                    "source":
                        "easyocr",
                }

                # ====================================================
                # PAGE NUMBER
                # ====================================================

                try:

                    provenance = (
                        picture.prov
                    )

                    if provenance:

                        page_no = (
                            provenance[0]
                            .page_no
                        )

                        metadata[
                            "page"
                        ] = page_no

                except Exception as e:

                    print(
                        f"Could not extract "
                        f"page number: {e}"
                    )

                # ====================================================
                # IMAGE CAPTION
                # ====================================================

                try:

                    caption = (
                        picture.caption_text(
                            doc
                        )
                    )

                    if caption:

                        metadata[
                            "caption"
                        ] = caption

                except Exception:

                    pass

                # ====================================================
                # CREATE LANGCHAIN DOCUMENT
                # ====================================================

                ocr_document = Document(

                    page_content=(
                        "[Image OCR]\n"
                        + extracted_text
                    ),

                    metadata=metadata,
                )

                ocr_documents.append(
                    ocr_document
                )

            except Exception as e:

                print(
                    f"Could not process image "
                    f"{index + 1}: {e}"
                )

        # ============================================================
        # RETURN OCR DOCUMENTS
        # ============================================================

        return ocr_documents


# ============================================================
# CACHED CONVERTER FACTORY
# ============================================================
# Building a DocumentConverter loads Docling's own layout/table/
# OCR pipeline models. Previously this happened on every single
# upload. It's now cached per language set at module level, so
# it's only built once per process.
# ============================================================

@lru_cache(maxsize=4)
def _build_converter(
    ocr_languages: Tuple[str, ...],
) -> DocumentConverter:

    # ============================================================
    # PDF PIPELINE
    # ============================================================

    pipeline_options = PdfPipelineOptions()

    # Enable Docling OCR for scanned pages.
    pipeline_options.do_ocr = True

    # Configure EasyOCR inside Docling.
    pipeline_options.ocr_options = (
        EasyOcrOptions(
            lang=list(ocr_languages)
        )
    )

    # Required for PictureItem.get_image().
    pipeline_options.generate_picture_images = True

    # ============================================================
    # CONVERTER
    # ============================================================

    return DocumentConverter(
        format_options={
            InputFormat.PDF:
                PdfFormatOption(
                    pipeline_options=
                        pipeline_options
                )
        }
    )