import streamlit as st
from app.config import settings

def chat_message(message: str, role: str = "bot"):
    """
    Display a chat message bubble for bot or user
    """
    if role == "bot":
        st.markdown(
            f'<div style="background-color:#F0F0F0; padding:10px; border-radius:10px; margin:5px 0;">🤖 {message}</div>',
            unsafe_allow_html=True
        )
    else:
        st.markdown(
            f'<div style="background-color:#D1E7DD; padding:10px; border-radius:10px; margin:5px 0; text-align:right;">🧑 {message}</div>',
            unsafe_allow_html=True
        )

def input_message(placeholder="اكتب رسالتك هنا..."):
    
    #Display input text box and send button side by side.
    #Returns: user_input (str), send (bool)

    input_col, button_col = st.columns([4,1])
    with input_col:
        # Use the same key as web_ui.py session_state for clearing
        user_input = st.text_input("", placeholder=placeholder, key="input_text")
    with button_col:
        send = st.button("➤")  # Unicode arrow
    return user_input, send
