# app/nlp/inference.py

import torch
from app.nlp.model_loader import ModelLoader
from app.config.settings import MAX_INPUT_LENGTH


class InferenceEngine:
    """
    Inference engine for the chatbot.
    Responsible for generating embeddings and responses.
    """

    def __init__(self):
        # Load the tokenizer and model from ModelLoader
        self.tokenizer, self.model, self.device = ModelLoader.load()

    def generate_embedding(self, text: str):
        """
        Convert input text into a numerical vector (embedding).

        Args:
            text (str): Input text string

        Returns:
            torch.Tensor: Embedding vector of shape (1, hidden_size)
        """
        # Tokenize the input text
        inputs = self.tokenizer(
            text,
            max_length=MAX_INPUT_LENGTH,
            truncation=True,
            padding="max_length",
            return_tensors="pt"
        )

        # Move tensors to the device (CPU or GPU)
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        # Forward pass (no gradient calculation)
        with torch.no_grad():
            outputs = self.model(**inputs)
            # Take the mean of the last hidden states as the embedding
            embedding = outputs.last_hidden_state.mean(dim=1)

        # Move embedding back to CPU
        return embedding.cpu()

    def generate_response(self, text: str):
        """
        Generate a response for the chatbot.
        Currently a placeholder that echoes the input.
        Can be extended with advanced conversation models (e.g., FLAN-T5, DialoGPT).

        Args:
            text (str): User input text

        Returns:
            str: Chatbot response
        """
        embedding = self.generate_embedding(text)
        # Placeholder: Echo the user's input
        response = f"Echo: {text}"
        return response
