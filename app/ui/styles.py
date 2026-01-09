# app/ui/styles.py

import streamlit as st
from app.config import settings

def set_custom_styles():
    """
    Apply custom CSS to the Streamlit interface.
    """

    st.markdown(
        f"""
        <style>
        /* Background color */
        .stApp {{
            background-color: #FFFFFF;
        }}

        /* Font and color for headers */
        h1, h2, h3, h4 {{
            font-family: 'Arial', sans-serif;
            color: #333333;
        }}

        /* Button styles */
        .stButton > button {{
            background-color: {settings.THEME_COLOR};
            color: white;
            border-radius: 8px;
            height: 40px;
            width: 100%;
            font-size: 16px;
            border: none;
            cursor: pointer;
            transition: background-color 0.3s ease;
        }}

        /* Button hover effect */
        .stButton > button:hover {{
            background-color: darken({settings.THEME_COLOR}, 10%);
        }}

        /* Input text box styles */
        input[type="text"] {{
            height: 40px;
            font-size: 16px;
            padding: 8px;
            border-radius: 6px;
            border: 1px solid #ccc;
        }}

        /* Scrollbar styling for chat area (optional) */
        ::-webkit-scrollbar {{
            width: 8px;
        }}
        ::-webkit-scrollbar-track {{
            background: #f1f1f1;
        }}
        ::-webkit-scrollbar-thumb {{
            background: #888;
            border-radius: 4px;
        }}
        ::-webkit-scrollbar-thumb:hover {{
            background: #555;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
