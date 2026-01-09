# app/utils/file_loader.py
import os
from typing import Optional

from app.config import settings
from app.config.logging_config import logger

# file type libraries
import PyPDF2
import docx


class FileLoader:
    
    # Responsible for loading and extracting text from different file types (txt, pdf, docx)
    

    def __init__(self, upload_dir: str = settings.UPLOAD_FOLDER):
        self.upload_dir = upload_dir
        os.makedirs(self.upload_dir, exist_ok=True)

    def is_allowed_file(self, filename: str) -> bool:

        # Check if file extension is allowed

        return (
            "." in filename
            and filename.rsplit(".", 1)[1].lower()
            in settings.ALLOWED_FILE_TYPES
        )

    def save_file(self, file) -> Optional[str]:
        
       # Save uploaded file to upload directory
       # Returns saved file path or None if not allowed
        
        if not self.is_allowed_file(file.name):
            logger.warning(f"File type not allowed: {file.name}")
            return None

        file_path = os.path.join(self.upload_dir, file.name)

        # Save the file
        try:
            with open(file_path, "wb") as f:
                f.write(file.getbuffer())
            logger.info(f"File saved: {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"Failed to save file {file.name}: {e}")
            return None

    # Load text content from file
    def load_text(self, file_path: str) -> str:
        
        ext = file_path.rsplit(".", 1)[1].lower()

        try:
            if ext == "txt":
                return self._load_txt(file_path)
            elif ext == "pdf":
                return self._load_pdf(file_path)
            elif ext == "docx":
                return self._load_docx(file_path)
            else:
                raise ValueError("Unsupported file type")
        except Exception as e:
            logger.error(f"Failed to load text from {file_path}: {e}")
            return ""

    
    # Private loaders
   
    def _load_txt(self, path: str) -> str:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
        logger.info("TXT file loaded successfully")
        return text

    def _load_pdf(self, path: str) -> str:
        text = ""
        with open(path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text += page.extract_text() or ""
        logger.info("PDF file loaded successfully")
        return text

    def _load_docx(self, path: str) -> str:
        doc = docx.Document(path)
        text = "\n".join([para.text for para in doc.paragraphs])
        logger.info("DOCX file loaded successfully")
        return text
