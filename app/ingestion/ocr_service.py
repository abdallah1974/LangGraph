from functools import lru_cache
from typing import List, Optional, Tuple

import easyocr


class OCRService:

    def __init__(
        self,
        languages: Optional[List[str]] = None,
        gpu: bool = False,
    ):

        if languages is None:
            languages = ["en", "ar"]

        print(
            f"Initializing EasyOCR: {languages}"
        )

        self.reader = easyocr.Reader(
            languages,
            gpu=gpu,
        )

        print("EasyOCR ready.")

    # ============================================================
    # EXTRACT TEXT
    # ============================================================

    def extract_text(self, image) -> str:

        if image is None:
            return ""

        try:

            results = self.reader.readtext(
                image
            )

            texts = []

            for result in results:

                if len(result) < 2:
                    continue

                text = result[1]

                if text and text.strip():

                    texts.append(
                        text.strip()
                    )

            return "\n".join(texts)

        except Exception as e:

            print(
                f"OCR failed: {e}"
            )

            return ""


# ============================================================
# CACHED SINGLETON FACTORY
# ============================================================
#
# EasyOCR loads its recognition/detection model weights from
# disk (and downloads them on first run) every time
# easyocr.Reader(...) is called.
#
# Previously, a new OCRService (and a raw easyocr.Reader) was
# created on every single document upload, which reloaded the
# OCR weights each time and made every upload slow.
#
# This factory caches ONE OCRService per distinct language set,
# so the weights are loaded once per process and reused for all
# subsequent uploads/loaders that ask for the same languages.
# ============================================================

@lru_cache(maxsize=4)
def get_ocr_service(
    languages: Tuple[str, ...] = ("en", "ar"),
    gpu: bool = False,
) -> OCRService:

    return OCRService(
        languages=list(languages),
        gpu=gpu,
    )