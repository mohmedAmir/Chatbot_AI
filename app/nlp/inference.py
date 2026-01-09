import torch
from app.nlp.model_loader import ModelLoader
from app.nlp.preprocess import TextPreprocessor
from app.nlp.retriever import Retriever
from app.config.settings import MAX_INPUT_LENGTH


class InferenceEngine:
    
    # Smart inference engine using embeddings + retrieval.

    def __init__(self):
        self.tokenizer, self.model, self.device = ModelLoader.load()
        self.retriever = Retriever()

        # Knowledge base (example)
        self._load_knowledge()

    def _load_knowledge(self):
        
        # Load static knowledge into retriever
        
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

    def generate_response(self, text: str, language="en", history=None) -> str:
        
        # Generate smart response using retrieval.
        

        clean_text = TextPreprocessor.clean(text)
        query_embedding = self.generate_embedding(clean_text)

        # Retrieve relevant knowledge
        results = self.retriever.retrieve(query_embedding, top_k=2)

        if not results:
            return "🤖 لا أملك معلومات كافية للإجابة على هذا السؤال."

        # Smart response construction
        if language == "ar":
            response = "📌 بناءً على معرفتي:\n"
            for r in results:
                response += f"- {r}\n"
        else:
            response = "📌 Based on my knowledge:\n"
            for r in results:
                response += f"- {r}\n"

        return response
