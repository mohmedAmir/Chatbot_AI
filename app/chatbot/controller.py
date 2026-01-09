# app/chatbot/controller.py

from app.nlp.inference import InferenceEngine
from app.nlp.memory import ChatMemory
from app.config import settings
from app.utils.helpers import clean_text, detect_language
from app.utils.logger import get_logger


logger = get_logger(__name__)

# Main Chatbot Controller
class ChatbotController:
    
    # Orchestrates input processing, language detection,
    # memory handling, and response generation.

    def __init__(self):
        self.engine = InferenceEngine()
        self.memory = ChatMemory(max_memory=settings.MAX_MEMORY_MESSAGES)

        logger.info("ChatbotController initialized")

    def get_response(self, user_input: str) -> str:
        
       # Main method to handle user input and return bot response.
        

        if not user_input or not user_input.strip():
            logger.warning("Empty user input received")
            return "⚠️ الرجاء إدخال نص."

        # Clean text
        cleaned_text = clean_text(user_input)

        # detect language
        language = detect_language(cleaned_text)
        if language not in settings.SUPPORTED_LANGUAGES:
            language = settings.DEFAULT_LANGUAGE

        logger.info(f"User input language detected: {language}")

        # generate response
        try:
            response = self.engine.generate_response(
                cleaned_text,
                language=language,
                history=self.memory.get_history()
            )
        except Exception as e:
            logger.error(f"Inference error: {e}")
            return "❌ حدث خطأ أثناء توليد الرد."

        # store in memory
        self.memory.add_message("user", cleaned_text)
        self.memory.add_message("bot", response)

        return response

    def clear_conversation(self):
        # Clear chat history
        self.memory.clear_history()
        logger.info("Conversation cleared")
