# app/chatbot/controller.py

from app.nlp.inference import InferenceEngine
from app.config.settings import SUPPORTED_LANGUAGES, DEFAULT_LANGUAGE, MAX_HISTORY_LENGTH


class ChatbotController:
    
    # Main controller for the chatbot.
    # Handles language detection, conversation memory, and response generation.

    def __init__(self):
        self.engine = InferenceEngine()
        self.history = []  # Conversation history (list of dicts)
        self.max_history = MAX_HISTORY_LENGTH

    
    def detect_language(self, text: str) -> str:
        
        # Detect the language of the input text.
        # Currently a simple check: if Arabic characters exist -> 'ar', else 'en'.
        
        for ch in text:
            if '\u0600' <= ch <= '\u06FF':
                return 'ar'
        return 'en'

    def add_to_history(self, user_input: str, bot_response: str):

        # Add a user-bot interaction to the conversation history.
        # Save conversation to history with limit.
        
       
        self.history.append({"user": user_input, "bot": bot_response})
        if len(self.history) > self.max_history:
            self.history.pop(0)  # Remove oldest entry

    def get_response(self, text: str) -> str:
        """ Main method to get a response from the chatbot.
            Detect language
            Generate response via InferenceEngine
            Store in history """

        # Detect language
        language = self.detect_language(text)
        if language not in SUPPORTED_LANGUAGES:
            language = DEFAULT_LANGUAGE

        # Generate response
        response = self.engine.generate_response(text)

        # Add to history
        self.add_to_history(text, response)

        return response
