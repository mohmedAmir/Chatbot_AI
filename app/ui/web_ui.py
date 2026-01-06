# app/ui/web_ui.py
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT))

from app.chatbot.controller import ChatbotController


import streamlit as st
from app.chatbot.controller import ChatbotController
from app.config.settings import PAGE_TITLE, PAGE_ICON, LAYOUT



# ==============================
# Initialize Chatbot Controller
# ==============================
chatbot = ChatbotController()

# ==============================
# Streamlit Page Config
# ==============================
st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON, layout=LAYOUT)

# ==============================
# Page Title
# ==============================
st.title(PAGE_TITLE)

# ==============================
# Input Text Box
# ==============================
user_input = st.text_input("Type your message:")

if st.button("Send"):
    if user_input.strip() != "":
        # Get chatbot response
        response = chatbot.get_response(user_input)

        # Display conversation history
        st.markdown("### Conversation History")
        for entry in chatbot.history:
            st.markdown(f"**You:** {entry['user']}")
            st.markdown(f"**Bot:** {entry['bot']}")
            st.markdown("---")
