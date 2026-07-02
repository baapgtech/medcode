"""
upload_agent.py

Upload Agent

Responsibilities
----------------
1. Receive uploaded clinical document (file_path OR raw_document)
2. Detect file type (if file_path provided)
3. Extract text if needed
4. Store document in graph state
"""

from pathlib import Path
from typing import Dict, Any

from parsers.pdf_parser import pdf_parser
from parsers.doc_parser import doc_parser


class UploadAgent:
    """
    Upload Agent
    """

    def __init__(self):
        self.supported_extensions = [
            ".pdf",
            ".docx",
            ".txt"
        ]

    def _read_txt(self, file_path: str) -> str:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    def load_document(self, file_path: str) -> str:

        path = Path(file_path)

        if not path.exists():
            raise FileNotFoundError(f"{file_path} not found.")

        suffix = path.suffix.lower()

        if suffix not in self.supported_extensions:
            raise ValueError(f"Unsupported file type: {suffix}")

        if suffix == ".pdf":
            return pdf_parser.extract_text(file_path)

        elif suffix == ".docx":
            return doc_parser.extract_text(file_path)

        elif suffix == ".txt":
            return self._read_txt(file_path)

        else:
            raise Exception("Unknown document type")

    def __call__(self, state: Dict[str, Any]) -> Dict[str, Any]:

        print("\n==============================")
        print("Upload Agent")
        print("==============================")

        # -------------------------------------------------
        # CASE 1: Streamlit / API input
        # -------------------------------------------------
        if state.get("raw_document"):

            document = state["raw_document"]

            print("Source      : raw_document (Streamlit/API)")
            print(f"Characters  : {len(document)}")

        # -------------------------------------------------
        # CASE 2: CLI / file upload path
        # -------------------------------------------------
        elif state.get("file_path"):

            file_path = state["file_path"]

            document = self.load_document(file_path)

            print("Source      : file_path")
            print(f"File        : {file_path}")
            print(f"Characters  : {len(document)}")

        # -------------------------------------------------
        # ERROR CASE
        # -------------------------------------------------
        else:
            raise ValueError(
                "State must contain either 'raw_document' or 'file_path'"
            )

        # -------------------------------------------------
        # STORE IN STATE (STANDARD KEY)
        # -------------------------------------------------
        state["document"] = document

        return state


upload_agent = UploadAgent()