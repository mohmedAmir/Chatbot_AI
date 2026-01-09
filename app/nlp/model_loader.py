# app/nlp/model_loader.py

import torch
from transformers import AutoTokenizer, AutoModel

from app.config import settings
from app.utils.logger import get_logger


logger = get_logger(__name__)


class ModelLoader:
    
    # Singleton-like loader for NLP models.
    # Loads tokenizer and model only once.
    

    _tokenizer = None
    _model = None
    _device = None
    _model_name = None

    @classmethod
    def load(cls, model_name: str = None):
        
        # Load tokenizer and model if not already loaded.

        if model_name is None:
            model_name = settings.MODEL_NAME

        if cls._model is None or cls._tokenizer is None or cls._model_name != model_name:
            try:
                cls._device = cls._get_device()
                cls._model_name = model_name

                logger.info(f"Loading model: {model_name}")
                logger.info(f"Using device: {cls._device}")

                cls._tokenizer = AutoTokenizer.from_pretrained(model_name)
                cls._model = AutoModel.from_pretrained(model_name)

                cls._model.to(cls._device)
                cls._model.eval()

                logger.info("Model loaded successfully")

            except Exception as e:
                logger.critical(f"Failed to load model: {e}")
                raise RuntimeError("Model loading failed")

        return cls._tokenizer, cls._model, cls._device

    @staticmethod
    def _get_device() -> torch.device:

        # Determine computation device (GPU or CPU).
        
        if settings.USE_GPU and torch.cuda.is_available():
            return torch.device("cuda")
        return torch.device("cpu")

    @classmethod
    def unload(cls):
        
        # Free model from memory (useful for large models).
        
        cls._tokenizer = None
        cls._model = None
        cls._device = None
        cls._model_name = None

        if torch.cuda.is_available():
            torch.cuda.empty_cache()

        logger.info("Model unloaded from memory")
