"""
pdf_parser.py

Extract text from PDF files for medical coding pipeline
"""

import os
from typing import List

try:
    from pypdf import PdfReader
except ImportError:
    PdfReader = None


class PDFParser:

    def __init__(self):
        pass

    def extract_text(self, file_path: str) -> str:

        if PdfReader is None:
            raise ImportError(
                "Please install pypdf:\n"
                "pip install pypdf"
            )

        if not os.path.exists(file_path):
            raise FileNotFoundError(file_path)

        reader = PdfReader(file_path)

        text = []

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text.append(page_text)

        return "\n".join(text)

    def extract_pages(self, file_path: str) -> List[str]:

        if PdfReader is None:
            raise ImportError(
                "Please install pypdf"
            )

        if not os.path.exists(file_path):
            raise FileNotFoundError(file_path)

        reader = PdfReader(file_path)

        pages = []

        for page in reader.pages:
            pages.append(page.extract_text() or "")

        return pages


# --------------------------------------------------
# Singleton Instance
# --------------------------------------------------

pdf_parser = PDFParser()


# --------------------------------------------------
# Compatibility Functions
# (Older agents expect these)
# --------------------------------------------------

def extract_pdf_text(file_path: str) -> str:
    """
    Returns complete text from a PDF.
    """
    return pdf_parser.extract_text(file_path)


def extract_pdf_pages(file_path: str):
    """
    Returns list of page texts.
    """
    return pdf_parser.extract_pages(file_path)