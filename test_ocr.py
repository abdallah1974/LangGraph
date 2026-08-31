from pathlib import Path
from typing import List, Dict, Any

import numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageFilter

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import (
    PdfPipelineOptions,
)
from docling.document_converter import (
    DocumentConverter,
    PdfFormatOption,
)

from app.ingestion.ocr_service import get_ocr_service


# ================================================================
# CONFIGURATION
# ================================================================

OUTPUT_DIR = Path("ocr_test_output")

# IMPORTANT:
# Tuple is required because get_ocr_service() is cached with
# functools.lru_cache.
OCR_LANGUAGES = ("en", "ar")


# ================================================================
# IMAGE PREPROCESSING
# ================================================================

def preprocess_image(
    image_array: np.ndarray,
) -> np.ndarray:

    """
    Preprocess an image before sending it to OCR.

    Steps:
        1. Convert to PIL
        2. Convert to RGB
        3. Upscale
        4. Grayscale
        5. Improve contrast
        6. Sharpen
        7. Convert back to NumPy

    This is especially useful for Arabic text because
    small Arabic characters and diacritics can be difficult
    for OCR engines to recognize.
    """

    try:

        # --------------------------------------------------------
        # Convert NumPy -> PIL
        # --------------------------------------------------------

        image = Image.fromarray(
            image_array
        )

        # --------------------------------------------------------
        # Handle transparency / unusual image modes
        # --------------------------------------------------------

        if image.mode != "RGB":

            # If image has alpha channel
            if image.mode == "RGBA":

                background = Image.new(
                    "RGB",
                    image.size,
                    "white",
                )

                background.paste(
                    image,
                    mask=image.getchannel("A"),
                )

                image = background

            else:

                image = image.convert(
                    "RGB"
                )

        # --------------------------------------------------------
        # Upscale
        #
        # Arabic characters can be very small.
        #
        # 3x usually gives OCR engines more information.
        # --------------------------------------------------------

        scale = 3

        width, height = image.size

        image = image.resize(
            (
                width * scale,
                height * scale,
            ),
            Image.Resampling.LANCZOS,
        )

        # --------------------------------------------------------
        # Grayscale
        # --------------------------------------------------------

        image = ImageOps.grayscale(
            image
        )

        # --------------------------------------------------------
        # Increase contrast
        # --------------------------------------------------------

        image = ImageEnhance.Contrast(
            image
        ).enhance(2.0)

        # --------------------------------------------------------
        # Sharpen
        # --------------------------------------------------------

        image = ImageEnhance.Sharpness(
            image
        ).enhance(2.0)

        image = image.filter(
            ImageFilter.SHARPEN
        )

        # --------------------------------------------------------
        # Convert back to NumPy
        # --------------------------------------------------------

        processed = np.array(
            image
        )

        return processed

    except Exception as e:

        print(
            f"Image preprocessing failed: {e}"
        )

        # Return original image if preprocessing fails
        return image_array


# ================================================================
# EXTRACT IMAGES FROM PDF USING DOCLING
# ================================================================

def extract_images(
    input_file: Path,
) -> List[Dict[str, Any]]:

    print("\n" + "=" * 70)
    print("EXTRACTING IMAGES USING DOCLING")
    print("=" * 70)

    # ------------------------------------------------------------
    # Configure Docling only to extract images.
    #
    # OCR is disabled because each OCR engine will receive
    # exactly the same extracted images.
    # ------------------------------------------------------------

    pipeline_options = PdfPipelineOptions()

    pipeline_options.do_ocr = False

    pipeline_options.generate_picture_images = True

    # ------------------------------------------------------------
    # Create converter
    # ------------------------------------------------------------

    converter = DocumentConverter(
        format_options={
            InputFormat.PDF:
                PdfFormatOption(
                    pipeline_options=pipeline_options
                )
        }
    )

    # ------------------------------------------------------------
    # Convert PDF
    # ------------------------------------------------------------

    print(
        f"\nConverting:"
        f"\n{input_file}"
    )

    result = converter.convert(
        str(input_file)
    )

    doc = result.document

    # ------------------------------------------------------------
    # Get PictureItems
    # ------------------------------------------------------------

    pictures = getattr(
        doc,
        "pictures",
        [],
    )

    print(
        f"\nImages detected: "
        f"{len(pictures)}"
    )

    images = []

    # ------------------------------------------------------------
    # Extract every image
    # ------------------------------------------------------------

    for index, picture in enumerate(
        pictures
    ):

        try:

            image = picture.get_image(
                doc
            )

            if image is None:

                print(
                    f"Image {index + 1}: "
                    f"Could not extract"
                )

                continue

            image_array = np.array(
                image
            )

            # ----------------------------------------------------
            # Page number
            # ----------------------------------------------------

            page = None

            try:

                provenance = picture.prov

                if provenance:

                    page = (
                        provenance[0]
                        .page_no
                    )

            except Exception:

                pass

            images.append(
                {
                    "index": index,
                    "image": image_array,
                    "page": page,
                }
            )

            print(
                f"Image {index + 1}: "
                f"{image.size}"
                f" | Page: {page}"
            )

        except Exception as e:

            print(
                f"Image {index + 1}: "
                f"ERROR - {e}"
            )

    print(
        f"\nSuccessfully extracted "
        f"{len(images)} images."
    )

    return images


# ================================================================
# EASY OCR
# ================================================================

def run_easyocr(
    images: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:

    print("\n" + "=" * 70)
    print("RUNNING EASYOCR")
    print("=" * 70)

    # ------------------------------------------------------------
    # Use cached OCR service
    # ------------------------------------------------------------

    reader = get_ocr_service(
        OCR_LANGUAGES
    ).reader

    results = []

    # ------------------------------------------------------------
    # Process every image
    # ------------------------------------------------------------

    for item in images:

        image_number = (
            item["index"] + 1
        )

        print(
            f"\nEasyOCR -> "
            f"Image {image_number}"
        )

        try:

            # ----------------------------------------------------
            # Preprocess
            # ----------------------------------------------------

            processed_image = (
                preprocess_image(
                    item["image"]
                )
            )

            # ----------------------------------------------------
            # OCR
            # ----------------------------------------------------

            ocr_results = (
                reader.readtext(
                    processed_image
                )
            )

            texts = []

            for result in ocr_results:

                if len(result) < 2:
                    continue

                text = result[1]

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

            if extracted_text:

                results.append(
                    {
                        "index": item["index"],
                        "page": item["page"],
                        "text": extracted_text,
                    }
                )

                print(
                    extracted_text
                )

            else:

                print(
                    "No text detected."
                )

        except Exception as e:

            print(
                f"EasyOCR ERROR: {e}"
            )

    return results


# ================================================================
# RAPIDOCR
# ================================================================
def run_rapidocr(
    images: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:

    print("\n" + "=" * 70)
    print("RUNNING RAPIDOCR")
    print("=" * 70)

    try:
        from rapidocr_onnxruntime import RapidOCR

    except ImportError:

        print("\nRapidOCR is not installed.")
        print(
            "Install it with:"
        )
        print(
            "python -m pip install rapidocr_onnxruntime"
        )

        return []

    # ------------------------------------------------------------
    # Initialize RapidOCR
    # ------------------------------------------------------------

    ocr = RapidOCR()

    results = []

    # ------------------------------------------------------------
    # Process images
    # ------------------------------------------------------------

    for item in images:

        image_number = item["index"] + 1

        print(
            f"\nRapidOCR -> Image {image_number}"
        )

        try:

            # ----------------------------------------------------
            # Run OCR
            # ----------------------------------------------------

            result = ocr(
                item["image"]
            )

            # ----------------------------------------------------
            # RapidOCR returns:
            #
            # (
            #     OCR_RESULTS,
            #     TIMING
            # )
            #
            # OCR_RESULTS:
            #
            # [
            #     [
            #         bbox,
            #         text,
            #         score
            #     ],
            #     ...
            # ]
            #
            # TIMING:
            #
            # [
            #     detection_time,
            #     classification_time,
            #     recognition_time
            # ]
            # ----------------------------------------------------

            if not result:

                print(
                    "No OCR result."
                )

                continue

            ocr_results = result[0]

            timing = (
                result[1]
                if len(result) > 1
                else None
            )

            # ----------------------------------------------------
            # Print timing separately
            # ----------------------------------------------------

            if timing:

                print(
                    f"Detection time: "
                    f"{timing[0]:.4f}s"
                )

                print(
                    f"Classification time: "
                    f"{timing[1]:.4f}s"
                )

                print(
                    f"Recognition time: "
                    f"{timing[2]:.4f}s"
                )

            # ----------------------------------------------------
            # Extract text
            # ----------------------------------------------------

            texts = []

            if ocr_results:

                for detection in ocr_results:

                    try:

                        # ------------------------------------------------
                        # Expected format:
                        #
                        # [
                        #     bbox,
                        #     text,
                        #     confidence
                        # ]
                        # ------------------------------------------------

                        if len(detection) < 3:
                            continue

                        bbox = detection[0]

                        text = detection[1]

                        score = detection[2]

                        if text is None:
                            continue

                        text = str(
                            text
                        ).strip()

                        if not text:
                            continue

                        texts.append(
                            text
                        )

                        print(
                            f"Text: {text}"
                        )

                        print(
                            f"Score: "
                            f"{float(score):.4f}"
                        )

                    except Exception as e:

                        print(
                            f"Detection parsing "
                            f"error: {e}"
                        )

                        continue

            # ----------------------------------------------------
            # Combine text
            # ----------------------------------------------------

            extracted_text = (
                "\n".join(texts)
                .strip()
            )

            # ----------------------------------------------------
            # Save
            # ----------------------------------------------------

            if extracted_text:

                results.append(
                    {
                        "index": item["index"],
                        "page": item["page"],
                        "text": extracted_text,
                    }
                )

                print(
                    "\nExtracted text:"
                )

                print(
                    extracted_text
                )

            else:

                print(
                    "No text detected."
                )

        except Exception as e:

            print(
                f"RapidOCR ERROR: "
                f"{type(e).__name__}: {e}"
            )

    return results


# ================================================================
# TESSERACT
# ================================================================

def run_tesseract(
    images: List[Dict[str, Any]]
) -> List[Dict[str, Any]]:

    print("\n" + "=" * 70)
    print("RUNNING TESSERACT")
    print("=" * 70)

    # ------------------------------------------------------------
    # Import pytesseract
    # ------------------------------------------------------------

    try:

        import pytesseract

    except ImportError:

        print(
            "\npytesseract is not installed."
        )

        print(
            "Install it with:"
        )

        print(
            "pip install pytesseract"
        )

        return []

    # ------------------------------------------------------------
    # Check Tesseract installation
    # ------------------------------------------------------------

    try:

        version = (
            pytesseract.get_tesseract_version()
        )

        print(
            f"\nTesseract version:"
            f" {version}"
        )

    except Exception as e:

        print(
            "\nERROR: Tesseract executable "
            "was not found."
        )

        print(
            f"Details: {e}"
        )

        print(
            "\nMake sure tesseract.exe is "
            "installed and available in PATH."
        )

        return []

    # ------------------------------------------------------------
    # Check available languages
    # ------------------------------------------------------------

    try:

        languages = (
            pytesseract.get_languages(
                config=""
            )
        )

        print(
            "\nAvailable Tesseract languages:"
        )

        print(
            languages
        )

        if "ara" not in languages:

            print(
                "\nWARNING:"
            )

            print(
                "Arabic language data 'ara' "
                "is NOT installed."
            )

            print(
                "\nTesseract will NOT be able "
                "to properly recognize Arabic."
            )

            print(
                "\nInstall Arabic trained data "
                "for Tesseract and run again."
            )

    except Exception as e:

        print(
            f"\nCould not check languages: {e}"
        )

    results = []

    # ------------------------------------------------------------
    # Process images
    # ------------------------------------------------------------

    for item in images:

        image_number = (
            item["index"] + 1
        )

        print(
            f"\nTesseract -> "
            f"Image {image_number}"
        )

        try:

            # ----------------------------------------------------
            # Preprocess
            # ----------------------------------------------------

            processed_image = (
                preprocess_image(
                    item["image"]
                )
            )

            # ----------------------------------------------------
            # Arabic + English
            #
            # IMPORTANT:
            #
            # Correct syntax is:
            #
            # ara+eng
            #
            # NOT:
            #
            # ["eng", "ara"]
            # ----------------------------------------------------

            text = (
                pytesseract.image_to_string(
                    processed_image,
                    lang="ara+eng",
                    config=(
                        "--oem 3 "
                        "--psm 6"
                    ),
                )
            )

            text = text.strip()

            if text:

                results.append(
                    {
                        "index": item["index"],
                        "page": item["page"],
                        "text": text,
                    }
                )

                print(
                    text
                )

            else:

                print(
                    "No text detected."
                )

        except Exception as e:

            print(
                f"Tesseract ERROR: {e}"
            )

    return results


# ================================================================
# SAVE OCR OUTPUT
# ================================================================

def save_ocr_output(
    input_file: Path,
    engine_name: str,
    results: List[Dict[str, Any]],
) -> Path:

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    output_path = (
        OUTPUT_DIR
        / f"{input_file.stem}_{engine_name}.md"
    )

    with output_path.open(
        "w",
        encoding="utf-8",
    ) as file:

        # --------------------------------------------------------
        # Only OCR text is written.
        # --------------------------------------------------------

        for item in results:

            file.write(
                f"## Image "
                f"{item['index'] + 1}\n\n"
            )

            if item["page"] is not None:

                file.write(
                    f"Page: "
                    f"{item['page']}\n\n"
                )

            file.write(
                item["text"]
            )

            file.write(
                "\n\n"
            )

    print(
        f"\nSaved:"
        f"\n{output_path}"
    )

    return output_path


# ================================================================
# MAIN
# ================================================================

def main():

    print("=" * 70)
    print("OCR ENGINE COMPARISON")
    print("=" * 70)

    # ------------------------------------------------------------
    # Ask for PDF
    # ------------------------------------------------------------

    file_path = input(
        "\nEnter PDF path:\n> "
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
    # Extract images once
    # ------------------------------------------------------------

    images = extract_images(
        input_file
    )

    if not images:

        print(
            "\nNo images were extracted."
        )

        return

    # ============================================================
    # EASY OCR
    # ============================================================

    easyocr_results = run_easyocr(
        images
    )

    easyocr_path = save_ocr_output(
        input_file,
        "easyocr",
        easyocr_results,
    )

    # ============================================================
    # RAPIDOCR
    # ============================================================

    rapidocr_results = run_rapidocr(
        images
    )

    rapidocr_path = save_ocr_output(
        input_file,
        "rapidocr",
        rapidocr_results,
    )

    # ============================================================
    # TESSERACT
    # ============================================================

    tesseract_results = run_tesseract(
        images
    )

    tesseract_path = save_ocr_output(
        input_file,
        "tesseract",
        tesseract_results,
    )

    # ============================================================
    # FINAL SUMMARY
    # ============================================================

    print("\n" + "=" * 70)
    print("OCR COMPARISON COMPLETED")
    print("=" * 70)

    print(
        f"\nInput:"
        f"\n{input_file}"
    )

    print(
        f"\nImages extracted:"
        f" {len(images)}"
    )

    print(
        "\nResults:"
    )

    print(
        f"  EasyOCR:"
        f"    {len(easyocr_results)} images"
    )

    print(
        f"  RapidOCR:"
        f"   {len(rapidocr_results)} images"
    )

    print(
        f"  Tesseract:"
        f" {len(tesseract_results)} images"
    )

    print(
        "\nOutput files:"
    )

    print(
        f"  {easyocr_path}"
    )

    print(
        f"  {rapidocr_path}"
    )

    print(
        f"  {tesseract_path}"
    )

    print(
        "\nOutput directory:"
    )

    print(
        OUTPUT_DIR
    )


# ================================================================
# ENTRY POINT
# ================================================================

if __name__ == "__main__":

    main()