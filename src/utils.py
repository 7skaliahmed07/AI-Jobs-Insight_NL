# src/utils.py
import re


def normalize_text(text: str) -> str:
    if not isinstance(text, str):
        return ""
        text = text.lower()
        text = re.sub(r"\s+", " ", text)
        return text.strip()