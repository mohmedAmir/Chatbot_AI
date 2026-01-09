# app/nlp/preprocess.py

import re


class TextPreprocessor:
    
    # Handles text cleaning and normalization
    # before feeding it to NLP models.
    

    @staticmethod
    def clean(text: str) -> str:
        if not text:
            return ""

        # Lowercase (safe for multilingual models)
        text = text.lower()

        # Remove URLs
        text = re.sub(r"http\S+|www\S+", "", text)

        # Remove emails
        text = re.sub(r"\S+@\S+", "", text)

        # Remove special characters (keep Arabic & English)
        text = re.sub(r"[^a-zA-Z0-9\u0600-\u06FF\s]", "", text)

        # Remove extra spaces
        text = re.sub(r"\s+", " ", text).strip()

        return text

    @staticmethod
    def truncate(text: str, max_length: int) -> str:
        """
        Truncate text safely by word count
        """
        words = text.split()
        return " ".join(words[:max_length])
