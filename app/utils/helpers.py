# app/utils/helpers.py
import re
import uuid
from typing import List


def clean_text(text: str) -> str:
    
    # Clean text by removing extra spaces and special characters
    
    if not text:
        return ""

    text = re.sub(r"\s+", " ", text)
    return text.strip()


def truncate_text(text: str, max_length: int = 500) -> str:
    
    # Truncate text to a maximum length
    
    if len(text) <= max_length:
        return text
    return text[:max_length] + "..."


def split_text(
    text: str,
    chunk_size: int = 300,
    overlap: int = 50
) -> List[str]:
    
    # Split text into overlapping chunks
    # Useful for embeddings or long documents
    
    chunks = []
    start = 0
    text_length = len(text)

    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)

        start = end - overlap
        if start < 0:
            start = 0

    return chunks


def detect_language(text: str) -> str:
    
    # Simple language detection (Arabic / English)
    
    if re.search(r"[\u0600-\u06FF]", text):
        return "ar"
    return "en"


def generate_id(prefix: str = "msg") -> str:
    
    # Generate unique ID
    
    return f"{prefix}_{uuid.uuid4().hex}"
