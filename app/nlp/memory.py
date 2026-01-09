# app/nlp/memory.py
import json
import os
from app.config import settings
from app.config.logging_config import logger

# Class to manage chatbot memory.
class ChatMemory:

    
    # Keeps track of conversation history and optionally saves it to a file.
    

    def __init__(self, max_memory=settings.MAX_MEMORY_MESSAGES):
        self.max_memory = max_memory
        self.history = []  # list of dicts: {"role": "user"/"bot", "message": "text"}

        # Load existing history if enabled
        if settings.SAVE_CHAT_HISTORY:
            self._load_history()

    def add_message(self, role: str, message: str):
        # Add a message to memory and trim if exceeding max memory
        if role not in ["user", "bot"]:
            logger.warning(f"Unknown role '{role}' in memory")
            return

        self.history.append({"role": role, "message": message})

        # Keep only the last N messages
        if len(self.history) > self.max_memory:
            self.history = self.history[-self.max_memory:]

        logger.info(f"Message added to memory: {role}: {message}")

        # Save history if enabled
        if settings.SAVE_CHAT_HISTORY:
            self._save_history()

    def get_history(self):
        # Return current conversation history
        return self.history

    def clear_history(self):
        # Clear the memory and optionally the file
        self.history = []
        logger.info("Chat memory cleared")
        if settings.SAVE_CHAT_HISTORY:
            if os.path.exists(settings.CHAT_HISTORY_PATH):
                os.remove(settings.CHAT_HISTORY_PATH)
                logger.info(f"Deleted history file: {settings.CHAT_HISTORY_PATH}")

    def _save_history(self):
         # Save conversation to file
        try:
            os.makedirs(os.path.dirname(settings.CHAT_HISTORY_PATH), exist_ok=True)
            with open(settings.CHAT_HISTORY_PATH, "w", encoding="utf-8") as f:
                json.dump(self.history, f, ensure_ascii=False, indent=4)
            logger.info("Chat history saved to file")
        except Exception as e:
            logger.error(f"Failed to save chat history: {e}")

    def _load_history(self):
        # Load conversation from file if exists
        try:
            if os.path.exists(settings.CHAT_HISTORY_PATH):
                with open(settings.CHAT_HISTORY_PATH, "r", encoding="utf-8") as f:
                    self.history = json.load(f)
                logger.info("Chat history loaded from file")
        except Exception as e:
            logger.error(f"Failed to load chat history: {e}")
            self.history = []
