# Chatbot AI


An intelligent chatbot application supporting both Arabic and English.  
It uses a local model with **conversation caching** and a **smart context system** to provide fast and accurate responses.

This chatbot is designed to simulate human-like conversations and can be used in multiple domains such as:

- Customer support
- Education and tutoring
- Technical assistance

The system leverages **advanced natural language processing (NLP) techniques** to understand user queries and generate context-aware responses.  
It is lightweight, easy to deploy locally, and can be adapted to different languages or datasets.  

Key features include:


---

### Features

- Modular, clean project structure

- Streamlit web UI for chat interaction

- NLP layer for embedding and response generation

- Multi-language input support (Arabic & English)

- Chat history stored in memory

- Easy to extend with new AI models

- Fast and responsive answers using cached results  

- Ability to remember recent conversation context while ignoring irrelevant messages like greetings 

- Direct, concise answers without unnecessary explanations 

- Automatic language detection between Arabic and English  

- User-friendly web interface built with Streamlit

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

## Installation

### Requirements
- Python 3.10 or higher
- Python libraries:


```bash
pip install -r requirements.txt
```

Clone the repository:

```bash
git clone https://github.com/mohmedAmir/Chatbot_AI.git
cd Chatbot_AI
```
## Create a virtual environment and install dependencies:

```bash

python -m venv venv
# Linux / Mac

source venv/bin/activate
# Windows
venv\Scripts\activate

pip install -r requirements.txt
```
# Running the Chatbot
To run the web interface:

```bash
streamlit run app/ui/web_ui.py
```
Open your browser at the URL provided by Streamlit (usually http://localhost:8501)

Type a message in the input box and press ➤ (Send)

Conversation history will appear below the input
