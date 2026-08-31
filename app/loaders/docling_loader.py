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
        output_dir: str = "test_output",
        ocr_languages: Optional[List[str]] = None,
    ):
        super().__init__(file_path)

        # ============================================================
        # OUTPUT DIRECTORY
        # ============================================================

        self.output_dir = Path(output_dir)

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        # ============================================================
        # OCR LANGUAGES
        # ============================================================

        self.ocr_languages: Tuple[str, ...] = tuple(
            ocr_languages
            if ocr_languages
            else ["en", "ar"]
        )

        # ============================================================
        # EASY OCR SERVICE
        # ============================================================
        # get_ocr_service() caches the EasyOCR reader so the model
        # does not get loaded again for every document.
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
        # 3. EXPORT DOCLING MARKDOWN
        # ============================================================

        print(
            "\nExporting document to Markdown..."
        )

        markdown = doc.export_to_markdown()

        if not markdown:
            markdown = ""

        # ============================================================
        # 4. EXTRACT IMAGES + OCR
        # ============================================================

        image_ocr = self._extract_images_and_ocr(
            doc
        )

        # ============================================================
        # 5. SAVE OCR OUTPUT SEPARATELY
        # ============================================================

        ocr_path = self._save_ocr_text(
            image_ocr
        )

        # ============================================================
        # 6. INSERT OCR INTO MARKDOWN
        # ============================================================

        markdown = self._inject_ocr_into_markdown(
            markdown,
            image_ocr,
        )

        markdown = markdown.strip()

        # ============================================================
        # 7. SAVE MARKDOWN
        # ============================================================

        markdown_path = self._save_markdown(
            markdown
        )

        # ============================================================
        # 8. CREATE LANGCHAIN DOCUMENT
        # ============================================================

        documents: List[Document] = []

        if markdown:

            documents.append(
                Document(
                    page_content=markdown,

                    metadata={
                        "file_name": self.file_path.name,

                        "file_type": (
                            self.file_path
                            .suffix
                            .lower()
                            .replace(".", "")
                        ),

                        "chunk_type": "text",

                        "source": "docling",

                        "markdown_path": str(
                            markdown_path
                        ),

                        "ocr_path": str(
                            ocr_path
                        ),
                    },
                )
            )

        # ============================================================
        # 9. SUMMARY
        # ============================================================

        print(
            "\n=================================================="
        )

        print(
            "PROCESSING COMPLETE"
        )

        print(
            "=================================================="
        )

        print(
            f"Markdown file : {markdown_path}"
        )

        print(
            f"OCR file      : {ocr_path}"
        )

        print(
            f"OCR images    : {len(image_ocr)}"
        )

        print(
            f"Characters    : {len(markdown)}"
        )

        print(
            f"Documents     : {len(documents)}"
        )

        print(
            "=================================================="
        )

        return documents

    # ================================================================
    # CREATE DOCLING CONVERTER
    # ================================================================

    def _create_converter(self):

        return _build_converter(
            self.ocr_languages
        )

    # ================================================================
    # EXTRACT IMAGES + OCR
    # ================================================================

    def _extract_images_and_ocr(
        self,
        doc,
    ) -> List[dict]:

        image_ocr: List[dict] = []

        # ============================================================
        # GET PICTURES
        # ============================================================

        pictures = getattr(
            doc,
            "pictures",
            [],
        )

        print(
            f"\nImages detected: {len(pictures)}"
        )

        if not pictures:

            print(
                "No PictureItems found."
            )

            return image_ocr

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
                # EXTRACT IMAGE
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
                # PIL IMAGE → NUMPY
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

                print(
                    "Running EasyOCR..."
                )

                ocr_results = (
                    self.ocr_reader.readtext(
                        image_array
                    )
                )

                # ====================================================
                # EXTRACT TEXT
                # ====================================================

                texts = []

                for result_item in ocr_results:

                    # EasyOCR format:
                    #
                    # [
                    #     bounding_box,
                    #     detected_text,
                    #     confidence
                    # ]

                    if len(result_item) < 2:
                        continue

                    text = result_item[1]

                    if not text:
                        continue

                    text = text.strip()

                    if text:
                        texts.append(text)

                extracted_text = (
                    "\n".join(texts)
                    .strip()
                )

                # ====================================================
                # NO OCR TEXT
                # ====================================================

                if not extracted_text:

                    print(
                        "No text detected "
                        "inside image."
                    )

                    continue

                # ====================================================
                # PAGE NUMBER
                # ====================================================

                page_no = None

                try:

                    provenance = (
                        picture.prov
                    )

                    if provenance:

                        page_no = (
                            provenance[0]
                            .page_no
                        )

                except Exception as e:

                    print(
                        f"Could not extract "
                        f"page number: {e}"
                    )

                # ====================================================
                # CAPTION
                # ====================================================

                caption = None

                try:

                    caption = (
                        picture.caption_text(
                            doc
                        )
                    )

                except Exception:

                    pass

                # ====================================================
                # STORE OCR RESULT
                # ====================================================

                image_ocr.append(
                    {
                        "index": index,

                        "text": extracted_text,

                        "page": page_no,

                        "caption": caption,
                    }
                )

                # ====================================================
                # PRINT OCR
                # ====================================================

                print(
                    "\n========== IMAGE OCR =========="
                )

                if page_no is not None:

                    print(
                        f"Page: {page_no}"
                    )

                print(
                    extracted_text
                )

                print(
                    "==============================="
                )

            except Exception as e:

                print(
                    f"Could not process image "
                    f"{index + 1}: {e}"
                )

        return image_ocr

    # ================================================================
    # SAVE OCR TEXT
    # ================================================================

    def _save_ocr_text(
        self,
        image_ocr: List[dict],
    ) -> Path:

        output_path = (
            self.output_dir
            / f"{self.file_path.stem}_ocr.txt"
        )

        with output_path.open(
            "w",
            encoding="utf-8",
        ) as file:

            # ========================================================
            # HEADER
            # ========================================================

            file.write(
                "OCR EXTRACTED TEXT\n"
            )

            file.write(
                "=" * 60
            )

            file.write(
                "\n\n"
            )

            file.write(
                f"Input document: "
                f"{self.file_path.name}\n"
            )

            file.write(
                f"OCR engine: EasyOCR\n"
            )

            file.write(
                f"OCR languages: "
                f"{', '.join(self.ocr_languages)}\n"
            )

            file.write(
                f"OCR images detected: "
                f"{len(image_ocr)}\n"
            )

            file.write(
                "\n"
            )

            # ========================================================
            # OCR RESULTS
            # ========================================================

            if not image_ocr:

                file.write(
                    "No OCR text detected.\n"
                )

            else:

                for item in image_ocr:

                    file.write(
                        "\n"
                    )

                    file.write(
                        "=" * 60
                    )

                    file.write(
                        "\n"
                    )

                    file.write(
                        f"IMAGE {item['index'] + 1}\n"
                    )

                    if item["page"] is not None:

                        file.write(
                            f"Page: "
                            f"{item['page']}\n"
                        )

                    if item["caption"]:

                        file.write(
                            f"Caption: "
                            f"{item['caption']}\n"
                        )

                    file.write(
                        "-" * 60
                    )

                    file.write(
                        "\n\n"
                    )

                    file.write(
                        item["text"]
                    )

                    file.write(
                        "\n"
                    )

        print(
            f"\nOCR text saved to:"
            f"\n{output_path}"
        )

        return output_path

    # ================================================================
    # INSERT OCR INTO MARKDOWN
    # ================================================================

    def _inject_ocr_into_markdown(
        self,
        markdown: str,
        image_ocr: List[dict],
    ) -> str:

        if not image_ocr:

            return markdown

        result = markdown

        for item in image_ocr:

            image_index = item["index"]
            page = item["page"]
            ocr_text = item["text"]

            # ========================================================
            # CREATE MARKDOWN OCR BLOCK
            # ========================================================

            replacement = (
                "\n\n"
                f"### Image OCR "
                f"{image_index + 1}\n\n"
            )

            if page is not None:

                replacement += (
                    f"**Page:** {page}\n\n"
                )

            replacement += (
                ocr_text
                + "\n\n"
            )

            # ========================================================
            # REPLACE DOCLING IMAGE PLACEHOLDER
            # ========================================================

            placeholder = "<!-- image -->"

            if placeholder in result:

                result = result.replace(
                    placeholder,
                    replacement,
                    1,
                )

            else:

                # ====================================================
                # IF DOCLING DID NOT GENERATE A PLACEHOLDER
                # ====================================================

                result += replacement

        return result

    # ================================================================
    # SAVE MARKDOWN
    # ================================================================

    def _save_markdown(
        self,
        markdown: str,
    ) -> Path:

        output_path = (
            self.output_dir
            / f"{self.file_path.stem}.md"
        )

        output_path.write_text(
            markdown,
            encoding="utf-8",
        )

        print(
            f"\nMarkdown saved to:"
            f"\n{output_path}"
        )

        return output_path


# ====================================================================
# CACHED DOCLING CONVERTER
# ====================================================================

@lru_cache(maxsize=4)
def _build_converter(
    ocr_languages: Tuple[str, ...],
) -> DocumentConverter:

    # ================================================================
    # PDF PIPELINE
    # ================================================================

    pipeline_options = PdfPipelineOptions()

    # Enable Docling OCR
    pipeline_options.do_ocr = True

    # Configure EasyOCR inside Docling
    pipeline_options.ocr_options = (
        EasyOcrOptions(
            lang=list(ocr_languages)
        )
    )

    # Required for PictureItem.get_image()
    pipeline_options.generate_picture_images = True

    # ================================================================
    # CONVERTER
    # ================================================================

    return DocumentConverter(
        format_options={
            InputFormat.PDF:
                PdfFormatOption(
                    pipeline_options=pipeline_options
                )
        }
    )

