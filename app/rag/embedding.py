"""
=========================================================
Embedding Generator
AI HR Copilot - Using Sentence Transformers (Local)
=========================================================
"""

from typing import List

from langchain_core.documents import Document
from langchain_community.embeddings import HuggingFaceEmbeddings


class EmbeddingGenerator:
    """
    Generates embeddings using local HuggingFace
    sentence-transformers model.
    No API key required.
    """

    def __init__(
        self,
        model: str = "all-MiniLM-L6-v2",
        google_api_key: str = None  # kept for compatibility, not used
    ):
        self.embeddings = HuggingFaceEmbeddings(
            model_name=model,
            model_kwargs={"device": "cpu"},
            encode_kwargs={"normalize_embeddings": True}
        )

    def get_embedding_model(self):
        return self.embeddings

    def embed_query(self, query: str) -> List[float]:
        return self.embeddings.embed_query(query)

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return self.embeddings.embed_documents(texts)

    def documents_to_text(self, documents: List[Document]) -> List[str]:
        return [doc.page_content for doc in documents]

    def embed_chunks(self, documents: List[Document]) -> List[List[float]]:
        texts = self.documents_to_text(documents)
        return self.embed_documents(texts)

    def embedding_dimension(self) -> int:
        vector = self.embed_query("AI HR Copilot")
        return len(vector)

    def similarity(self, text1: str, text2: str):
        vector1 = self.embed_query(text1)
        vector2 = self.embed_query(text2)
        return vector1, vector2
