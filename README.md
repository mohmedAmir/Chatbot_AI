# Chatbot AI


An intelligent chatbot application supporting both Arabic and English.  
It uses a local model with **conversation caching** and a **smart context system** to provide fast and accurate responses.

This chatbot is designed to simulate human-like conversations and can be used in multiple domains such as:

- Customer support
- Education and tutoring
- Technical assistance

The system leverages **advanced natural language processing (NLP) techniques** to understand user queries and generate context-aware responses.  
It is lightweight, easy to deploy locally, and can be adapted to different languages or datasets.  

---

## Key Features

- Fast and accurate responses
- Smart context management for meaningful conversations
- Lightweight and easy to deploy locally
- Multilingual support (Arabic & English)
- Adaptable to different datasets and domains

## Technologies & Model

This chatbot uses the **Qwen/Qwen2.5‑0.5B‑Instruct** model from Hugging Face Transformers, a multilingual instruction‑tuned LLM that supports Arabic and English efficiently. :contentReference[oaicite:6]{index=6}

- Python 3.x
- Streamlit (UI)
- Hugging Face Transformers
- Model: **Qwen/Qwen2.5-0.5B-Instruct** (for conversational AI)
- Local caching system for conversation history
- NLP techniques for context-aware responses

### Why Qwen2.5‑0.5B?

- Lightweight and efficient for local deployment
- Supports multilingual generation including Arabic
- Suitable for instruction following and conversational tasks

The model is loaded in `app/nlp/model_loader.py` and used for generating responses with context awareness.


## Example Conversation

**User:** Hello, how can I improve my coding skills?  
**Chatbot:** You can start with Python tutorials, practice small projects, and gradually learn frameworks like Streamlit or Transformers.  

**User:** أريد تعلم تحليل النصوص باللغة العربية  
**Chatbot:** يمكنك استخدام مكتبات مثل NLTK و SpaCy، مع نماذج جاهزة مثل Qwen2.5-Instruct لدعم العربية.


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
