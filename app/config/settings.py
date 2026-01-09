# app/config/settings.py
import os
from dotenv import load_dotenv

load_dotenv()


# General App Settings

APP_NAME = "AI Multilingual Chatbot"
APP_VERSION = "0.1.0"
DEBUG = True

 
# NLP / Model Settings
 
AVAILABLE_MODELS = {
    "lite": "distilbert-base-multilingual-cased",
    "medium": "bert-base-multilingual-cased",
    "advanced": "gpt-4.1"
}
MODEL_NAME = AVAILABLE_MODELS["lite"]
MAX_INPUT_LENGTH = 256
USE_GPU = True
TEMPERATURE = 0.7

# API Keys
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

 
# Language Settings
 
SUPPORTED_LANGUAGES = ["ar", "en"]
DEFAULT_LANGUAGE = "en"
LANGUAGE_FALLBACK = "en"

 
# UI Settings (Streamlit)
 
PAGE_TITLE = "AI Chatbot"
PAGE_ICON = "🤖"
LAYOUT = "centered"
THEME_COLOR = "#4CAF50"  # Green    
 
# Chatbot Behavior
 
MAX_HISTORY_LENGTH = 5
MAX_MEMORY_MESSAGES = 20
SAVE_CHAT_HISTORY = True
CHAT_HISTORY_PATH = "data/chat_history.json"

 
# File Upload Settings
 
UPLOAD_FOLDER = "data/uploads"
ALLOWED_FILE_TYPES = ["txt", "pdf", "docx"]
