import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT))

import streamlit as st
from app.chatbot.controller import ChatbotController
from app.ui import components, styles
from app.config.settings import PAGE_TITLE, PAGE_ICON, LAYOUT
from app.nlp.memory import ChatMemory
from app.nlp.free_llm import generate_answer_cached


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

# Initialize chat_history_displayed flag
if "chat_history_displayed" not in st.session_state:
    st.session_state.chat_history_displayed = False


# Page Title

st.title(PAGE_TITLE)

# Display Chat History once
if not st.session_state.chat_history_displayed:
    for msg in memory.get_history():
        components.chat_message(msg["message"], role=msg["role"])
    st.session_state.chat_history_displayed = True





# clean context from memory

def get_clean_context(memory, last_n=5):
    last_messages = memory.get_history()[-last_n:]
    context_lines = []

    for msg in last_messages:
        # ignore user greetings
        if msg['role'] == 'user' and msg['message'].strip().lower() in ["hello", "hi", "hey", "اهلا", "مرحبا", "السلام عليكم"]:
            continue
        # ignore bot greetings
        if msg['role'] == 'bot' and any(greet in msg['message'].lower() for greet in ["hello", "hi", "hey", "اهلا", "مرحبا", "السلام عليكم"]):
            continue
        context_lines.append(msg['message'])
    
    return "\n".join(context_lines)

# Function to send message

def send_message():
    user_input = st.session_state.input_text.strip()
    if not user_input:
        return

    greetings_ar = ["اهلا", "مرحبا", "السلام عليكم"]
    greetings_en = ["hello", "hi", "hey"]

    if user_input.lower() in greetings_ar + greetings_en:
        bot_response = ""  # do not generate response for greetings
    else:
        # use get_clean_context to avoid greetings in context
        context = get_clean_context(memory, last_n=5)
        bot_response = generate_answer_cached(
            question=user_input,
            context=context,
            language="ar" if not user_input[0].isascii() else "en"
        )

    if bot_response:
        memory.add_message("user", user_input)
        memory.add_message("bot", bot_response)
        components.chat_message(user_input, role="user")
        components.chat_message(bot_response, role="bot")

    # reset input box
    st.session_state["input_text"] = ""

    user_input = st.session_state.input_text.strip()
    if not user_input:
        return

    
    # detect response
    
    greetings_ar = ["اهلا", "مرحبا", "السلام عليكم"]
    greetings_en = ["hello", "hi", "hey"]

    if user_input.lower() in greetings_ar:
        bot_response = "👋 مرحبًا! كيف أقدر أساعدك؟"
    elif user_input.lower() in greetings_en:
        bot_response = "👋 Hello! How can I help you?"
    else:
       
        # use last 3 messages as context
        
        last_messages = memory.get_history()[-3:]  # get last 3 messages
        context = "\n".join([f"{msg['role']}: {msg['message']}" for msg in last_messages])

        bot_response = generate_answer_cached(
            question=user_input,
            context=context,
            language="ar" if not user_input[0].isascii() else "en"
        )


    
    # save to memory
    
    memory.add_message("user", user_input)
    memory.add_message("bot", bot_response)

    
    # show messages in chat
    
    components.chat_message(user_input, role="user")
    components.chat_message(bot_response, role="bot")

    
    # reset input box
    
    st.session_state["input_text"] = ""


# User Input

st.text_input(
    "اكتب رسالتك هنا...",
    key="input_text",
    placeholder="اكتب رسالتك هنا...",
    on_change=send_message
)


# Send Button

if st.button("➤"):
    send_message()
