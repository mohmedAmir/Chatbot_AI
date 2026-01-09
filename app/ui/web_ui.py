import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT))

import streamlit as st
from app.chatbot.controller import ChatbotController
from app.ui import components, styles
from app.config.settings import PAGE_TITLE, PAGE_ICON, LAYOUT
from app.nlp.memory import ChatMemory


# Streamlit Page Config

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT
)


# Apply Custom Styles

styles.set_custom_styles()


# Initialize Chatbot & Memory

if "chatbot" not in st.session_state:
    st.session_state.chatbot = ChatbotController()

if "memory" not in st.session_state:
    st.session_state.memory = ChatMemory()

chatbot = st.session_state.chatbot
memory = st.session_state.memory


# Initialize input_text in session_state

if "input_text" not in st.session_state:
    st.session_state.input_text = ""


# Page Title

st.title(PAGE_TITLE)


# Display Chat History

for msg in memory.get_history():
    components.chat_message(msg["message"], role=msg["role"])


# Function to send message

def send_message():
    user_input = st.session_state.input_text
    if user_input.strip():
        # Add user message
        memory.add_message("user", user_input)

        # Get bot response
        bot_response = chatbot.get_response(user_input)

        # Add bot message
        memory.add_message("bot", bot_response)

        # Clear input text after sending
        st.session_state.input_text = ""


# User Input

st.text_input(
    "اكتب رسالتك هنا...",
    key="input_text",
    placeholder="اكتب رسالتك هنا...",
    on_change=send_message
)

# Button with Unicode arrow
send = st.button("➤")
if send:
    send_message()
