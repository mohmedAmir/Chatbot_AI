# app/nlp/retriever.py

import torch
from typing import List


class Retriever:
    
    # Simple in-memory retriever using cosine similarity.
    

    def __init__(self):
        self.documents = []
        self.embeddings = []

    def add_document(self, text: str, embedding: torch.Tensor):
        
        # Store document text and its embedding
        
        self.documents.append(text)
        self.embeddings.append(embedding)

    def retrieve(self, query_embedding: torch.Tensor, top_k: int = 3) -> List[str]:
        
        # Retrieve top-k most similar documents
        
        if not self.embeddings:
            return []

        # Stack embeddings
        doc_embeddings = torch.vstack(self.embeddings)

        # Normalize
        query_embedding = torch.nn.functional.normalize(query_embedding, dim=1)
        doc_embeddings = torch.nn.functional.normalize(doc_embeddings, dim=1)

        # Cosine similarity
        scores = torch.mm(query_embedding, doc_embeddings.T)

        # Top-k indices
        top_indices = torch.topk(scores, k=min(top_k, len(self.documents))).indices[0]

        return [self.documents[i] for i in top_indices]
