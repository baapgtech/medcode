"""
Application Configuration

Loads all configuration values from environment variables.
"""

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:

    # -------------------------------
    # OpenAI
    # -------------------------------
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")

    MODEL_NAME: str = os.getenv(
        "MODEL_NAME",
        "gpt-4.1-mini"
    )

    TEMPERATURE: float = float(
        os.getenv("TEMPERATURE", "0")
    )

    MAX_TOKENS: int = int(
        os.getenv("MAX_TOKENS", "2000")
    )

    # -------------------------------
    # Neo4j
    # -------------------------------
    NEO4J_URI: str = os.getenv(
        "NEO4J_URI",
        "bolt://localhost:7687"
    )

    NEO4J_USERNAME: str = os.getenv(
        "NEO4J_USERNAME",
        "neo4j"
    )

    NEO4J_PASSWORD: str = os.getenv(
        "NEO4J_PASSWORD",
        "pradeep11"
    )

    # -------------------------------
    # Chroma
    # -------------------------------
    CHROMA_DB_PATH: str = os.getenv(
        "CHROMA_DB_PATH",
        "./vector_db"
    )

    COLLECTION_NAME: str = os.getenv(
        "COLLECTION_NAME",
        "medical_coding"
    )

    # -------------------------------
    # Embedding
    # -------------------------------
    EMBEDDING_MODEL: str = os.getenv(
        "EMBEDDING_MODEL",
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    # -------------------------------
    # Project
    # -------------------------------
    PROJECT_NAME: str = "Medical Coding GraphRAG"

    LOG_LEVEL: str = os.getenv(
        "LOG_LEVEL",
        "INFO"
    )

    DATA_FOLDER: str = "./knowledge"

    OUTPUT_FOLDER: str = "./outputs"

    CHUNK_SIZE: int = 800

    CHUNK_OVERLAP: int = 150

    TOP_K: int = 5

    CONFIDENCE_THRESHOLD: float = 0.75


settings = Settings()