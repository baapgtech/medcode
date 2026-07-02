"""
helpers.py

Utility helpers for medical coding pipeline
"""

import re


def clean_text(text: str) -> str:

    text = text.lower()

    text = re.sub(r"\s+", " ", text)

    text = re.sub(r"[^a-z0-9 .,:-]", "", text)

    return text.strip()


def normalize_code(code: str) -> str:

    return code.strip().upper()


def safe_get(d: dict, key: str, default=None):

    if not isinstance(d, dict):
        return default

    return d.get(key, default)