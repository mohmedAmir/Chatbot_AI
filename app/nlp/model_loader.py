# app/nlp/model_loader.py

import torch
from transformers import AutoTokenizer, AutoModel
from app.config.settings import MODEL_NAME, USE_GPU


class ModelLoader:
    _tokenizer = None
    _model = None
    _device = None

    @classmethod
    def load(cls):
        
        # Load tokenizer and model only once (Singleton-like behavior)


        
        if cls._tokenizer is None or cls._model is None:
            cls._device = cls._get_device()
            
            print(f"[INFO] Loading model: {MODEL_NAME}")
            print(f"[INFO] Using device: {cls._device}")

            cls._tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
            cls._model = AutoModel.from_pretrained(MODEL_NAME)
            cls._model.to(cls._device)
            cls._model.eval()

        return cls._tokenizer, cls._model, cls._device

    @staticmethod
    def _get_device():
        # Determine the device to use (GPU or CPU)
        if USE_GPU and torch.cuda.is_available():
            # Use GPU if available and allowed
            return torch.device("cuda")
        # Fallback to CPU
        return torch.device("cpu")
