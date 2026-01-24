# app/nlp/free_llm.py

from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

MODEL_NAME = "Qwen/Qwen2.5-0.5B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME, local_files_only=True)
model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    local_files_only=True,
    device_map="auto",
    torch_dtype=torch.float16 if torch.cuda.is_available() else torch.float32
)


# CACHE

cache = {}

def generate_answer_cached(question, context, language="ar"):
    key = f"{language}:{question}"
    if key in cache:
        return cache[key]
    answer = generate_answer(question, context, language)
    cache[key] = answer
    return answer


# generate_answer


greetings_ar = ["اهلا", "مرحبا", "السلام عليكم"]
greetings_en = ["hello", "hi", "hey"]

def generate_answer(question: str, context: str, language="ar") -> str:
    # answer greetings directly
    if language == "ar" and question.strip().lower() in greetings_ar:
        return "👋 مرحبًا! كيف أقدر أساعدك؟"
    if language != "ar" and question.strip().lower() in greetings_en:
        return "👋 Hello! How can I help you?"
    
    greetings = ["hello", "hi", "hey", "مرحبا", "السلام عليكم"]
    if question.lower() in greetings:
        return "👋 مرحبًا! كيف أقدر أساعدك؟" if language=="ar" else "👋 Hello! How can I help you?"

    if language == "ar":
        prompt = f"""
    أنت مساعد ذكي وموجّه.
    ❗ أجب فقط باستخدام المعلومات التالية.
    ❗ لا تفسّر أكثر من اللازم.
    ❗ لا تكتب لغات أخرى.
    ❗ لا تخترع معلومات غير موجودة في البيانات المعطاة.

    المعلومات:
    {context}

    السؤال:
    {question}

    الإجابة المختصرة:
    """
    else:
        prompt = f"""
    You are a helpful assistant.
    - Answer only using the given context.
    - Do not add extra explanations.
    - Do not invent information.
    - Answer in English only.

    Context:
    {context}

    Question:
    {question}

    Short Answer:
    """

    inputs = tokenizer(prompt, return_tensors="pt").to(model.device)
    outputs = model.generate(
        **inputs,
        max_new_tokens=120,
        temperature=0.4,
        do_sample=True,
    )

    return tokenizer.decode(outputs[0], skip_special_tokens=True)
