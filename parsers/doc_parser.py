"""
doc_parser.py

Extract text from Microsoft Word (.docx) files
"""

import os
from typing import List

try:
    import docx
except ImportError:
    docx = None


class DocParser:

    def __init__(self):
        pass

    def extract_text(self, file_path: str) -> str:

        if docx is None:
            raise ImportError(
                "Please install python-docx\n"
                "pip install python-docx"
            )

        if not os.path.exists(file_path):
            raise FileNotFoundError(file_path)

        document = docx.Document(file_path)

        text = []

        for para in document.paragraphs:

            if para.text.strip():
                text.append(para.text)

        return "\n".join(text)

    def extract_paragraphs(self, file_path: str) -> List[str]:

        if docx is None:
            raise ImportError(
                "Please install python-docx"
            )

        if not os.path.exists(file_path):
            raise FileNotFoundError(file_path)

        document = docx.Document(file_path)

        paragraphs = []

        for para in document.paragraphs:

            if para.text.strip():
                paragraphs.append(para.text)

        return paragraphs


# ---------------------------------------------------
# Singleton
# ---------------------------------------------------

doc_parser = DocParser()


# ---------------------------------------------------
# Compatibility functions
# ---------------------------------------------------

def extract_doc_text(file_path: str) -> str:
    """
    Older agents call this function.
    """
    return doc_parser.extract_text(file_path)


def extract_doc_paragraphs(file_path: str):
    """
    Returns all document paragraphs.
    """
    return doc_parser.extract_paragraphs(file_path)