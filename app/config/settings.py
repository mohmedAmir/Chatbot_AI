# app/config/settings.py

# ======================
# General App Settings
# ======================

APP_NAME = "AI Multilingual Chatbot"
APP_VERSION = "0.1.0"
DEBUG = True



# NLP / Model Settings


# lite model 
MODEL_NAME = "distilbert-base-multilingual-cased"

# maximum length of input text
MAX_INPUT_LENGTH = 256

# if GPU is available, use it
USE_GPU = True



# Language Settings (enlish and arabic)


SUPPORTED_LANGUAGES = ["ar", "en"]
DEFAULT_LANGUAGE = "en"



# UI Settings (Streamlit)


PAGE_TITLE = "AI Chatbot"
PAGE_ICON = "🤖"
LAYOUT = "centered"



# Chatbot Behavior

MAX_HISTORY_LENGTH = 5
TEMPERATURE = 0.7
