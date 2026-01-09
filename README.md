# AI Chatbot with Streamlit

An AI-powered chatbot built with **Python** and **Streamlit**, designed to handle multi-language input and provide intelligent responses using NLP models.

## Project Structure:

```
chatbot_ai/
├── app/
│   ├── __init__.py
│   ├── config/
│   │   └── settings.py
│   ├── chatbot/
│   │   └── controller.py
│   ├── nlp/
│   │   ├── model_loader.py
│   │   ├── inference.py
│   │   ├── preprocess.py
│   │   ├── retriever.py
│   │   └── memory.py
│   ├── ui/
│   │   ├── web_ui.py
│   │   ├── components.py
│   │   └── styles.py
│   └── utils/
│       └── helpers.py
├── data/                  
│   └── ...
├── .env                   # Environment variables
├── .gitignore
├── requirements.txt
└── README.md
```
Features

Modular, clean project structure

Streamlit web UI for chat interaction

NLP layer for embedding and response generation

Multi-language input support (Arabic & English)

Chat history stored in memory

Easy to extend with new AI models

# Installation

### Clone the repository:

```
git clone https://github.com/USERNAME/chatbot-ai-streamlit.git
cd chatbot-ai-streamlit
```

#### Create and activate a Python environment (optional but recommended):
```
conda create -n chatbot python=3.12
conda activate chatbot
```

## Install dependencies:
```
pip install -r requirements.txt
```

## Running the Chatbot:

```
streamlit run app/ui/web_ui.py
```

Open your browser at the URL provided by Streamlit (usually http://localhost:8501)

Type a message in the input box and press ➤ (Send)

Conversation history will appear below the input

### How to Extend

Add new NLP models in app/nlp/

Update InferenceEngine in inference.py for advanced response generation

Customize UI by modifying components.py and styles.py

Change app settings via .env without modifying the code