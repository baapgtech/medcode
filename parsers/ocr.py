"""
ocr.py

OCR fallback for scanned medical documents
"""

from typing import Optional

try:
    import pytesseract
    from PIL import Image
except Exception:
    pytesseract = None
    Image = None


class OCRParser:

    def __init__(self, lang: str = "eng"):
        self.lang = lang

    def image_to_text(self, image_path: str) -> str:

        if pytesseract is None:
            raise ImportError(
                "Install pytesseract and pillow: "
                "pip install pytesseract pillow"
            )

        if Image is None:
            raise ImportError("Pillow missing")

        img = Image.open(image_path)

        text = pytesseract.image_to_string(
            img,
            lang=self.lang
        )

        return text

    def is_available(self) -> bool:
        return pytesseract is not None


ocr_parser = OCRParser()