"""
=========================================================
RAG Service
AI HR Copilot
=========================================================
"""

from fastapi import HTTPException

from app.rag.retrieval import DocumentRetrieval
from app.prompts.hr_chat_prompt import (
    HR_CHAT_PROMPT,
    HR_SUMMARY_PROMPT,
    HR_FAQ_PROMPT
)
from app.services.groq_service import GroqService


class RAGService:
    """
    HR Policy RAG Service
    """

    def __init__(self):

        self.retriever = DocumentRetrieval()

    # =====================================================
    # Ask Question
    # =====================================================

    def ask_question(
        self,
        question: str,
        namespace: str = "hr-policy"
    ):

        context = self.retriever.get_context(
            query=question,
            namespace=namespace,
            top_k=5
        )

        if not context or context.strip() == "":
            return {
                "question": question,
                "answer": "No relevant HR documents found. Please upload and process an HR policy document first using POST /hr-chat/process.",
                "sources": []
            }

        prompt = HR_CHAT_PROMPT.template.replace("{context}", context).replace("{question}", question)

        answer = GroqService.generate(prompt)

        sources = self.retriever.get_sources(
            query=question,
            namespace=namespace,
            top_k=5
        )

        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }

    # =====================================================
    # Retrieve Context
    # =====================================================

    def retrieve_context(
        self,
        question: str,
        namespace: str = "hr-policy"
    ):

        return self.retriever.retrieve_with_metadata(
            query=question,
            namespace=namespace
        )

    # =====================================================
    # Summarize HR Policy
    # =====================================================

    def summarize_document(
        self,
        question: str,
        namespace: str = "hr-policy"
    ):

        context = self.retriever.get_context(
            query=question,
            namespace=namespace
        )

        prompt = HR_SUMMARY_PROMPT.template.replace("{context}", context)

        summary = GroqService.generate(prompt)

        return {
            "summary": summary
        }

    # =====================================================
    # Generate FAQs
    # =====================================================

    def generate_faq(
        self,
        question: str,
        namespace: str = "hr-policy"
    ):

        context = self.retriever.get_context(
            query=question,
            namespace=namespace
        )

        prompt = HR_FAQ_PROMPT.template.replace("{context}", context)

        faqs = GroqService.generate(prompt)

        return {
            "faqs": faqs
        }

    # =====================================================
    # Answer With Citations
    # =====================================================

    def answer_with_citations(
        self,
        question: str,
        namespace: str = "hr-policy"
    ):

        result = self.ask_question(
            question=question,
            namespace=namespace
        )

        citations = []

        for source in result["sources"]:

            citations.append(
                {
                    "source": source["source"],
                    "page": source["page"]
                }
            )

        return {
            "question": result["question"],
            "answer": result["answer"],
            "citations": citations
        }

    # =====================================================
    # Chat
    # =====================================================

    def chat(
        self,
        question: str,
        namespace: str = "hr-policy"
    ):

        return self.ask_question(
            question=question,
            namespace=namespace
        )

    # =====================================================
    # Preview Retrieved Context
    # =====================================================

    def preview_context(
        self,
        question: str,
        namespace: str = "hr-policy"
    ):

        docs = self.retriever.retrieve(
            query=question,
            namespace=namespace
        )

        preview = []

        for doc in docs:

            preview.append(
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
            )

        return preview

    # =====================================================
    # Health Check
    # =====================================================

    def health(self):

        return {
            "status": "Healthy",
            "service": "HR Policy RAG Service"
        }