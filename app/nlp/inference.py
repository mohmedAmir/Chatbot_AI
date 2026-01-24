import torch
from app.nlp.model_loader import ModelLoader
from app.nlp.preprocess import TextPreprocessor
from app.nlp.retriever import Retriever
from app.nlp.free_llm import generate_answer
from app.config.settings import MAX_INPUT_LENGTH
from app.nlp.free_llm import generate_answer_cached


class InferenceEngine:
    """Smart inference engine: embeddings + retrieval + LLM"""
    
    def __init__(self):
        self.tokenizer, self.model, self.device = ModelLoader.load()
        self.retriever = Retriever()
        self._load_knowledge()

    def _load_knowledge(self):
        knowledge = [
            "الذكاء الاصطناعي هو فرع من علوم الحاسوب يهتم بمحاكاة الذكاء البشري.",
            "Machine learning is a subset of AI that focuses on learning from data.",
            "يمكن استخدام الشات بوت في خدمة العملاء والتعليم والدعم الفني."
        ]
        for text in knowledge:
            clean_text = TextPreprocessor.clean(text)
            emb = self.generate_embedding(clean_text)
            self.retriever.add_document(text, emb)

    def generate_embedding(self, text: str):
        inputs = self.tokenizer(
            text,
            max_length=MAX_INPUT_LENGTH,
            truncation=True,
            padding="max_length",
            return_tensors="pt"
        )
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        with torch.no_grad():
            outputs = self.model(**inputs)
            embedding = outputs.last_hidden_state.mean(dim=1)

        return embedding.cpu()

    def generate_response(self, text: str, language="ar", history=None) -> str:
        clean_text = TextPreprocessor.clean(text)

        # 🔹 تحيات فورية
        greetings = ["hello", "hi", "hey", "مرحبا", "السلام عليكم"]
        if clean_text.lower() in greetings:
            return "👋 مرحبًا! كيف أقدر أساعدك؟" if language == "ar" else "👋 Hello! How can I help you?"

        query_embedding = self.generate_embedding(clean_text)
        results = self.retriever.retrieve(query_embedding, top_k=3)

        if not results:
            return "🤖 لا أملك معلومات كافية للإجابة على هذا السؤال."

        context = "\n".join(results)
        return generate_answer_cached(question=text, context=context, language=language)
