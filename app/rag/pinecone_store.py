"""
=========================================================
Pinecone Vector Store
AI HR Copilot
=========================================================
"""

import uuid
from typing import List

from pinecone import Pinecone, ServerlessSpec
from langchain_core.documents import Document

from app.core.config import settings
from app.rag.embedding import EmbeddingGenerator


class PineconeStore:

    def __init__(self):

        self.pc = Pinecone(
            api_key=settings.PINECONE_API_KEY
        )

        self.index_name = settings.PINECONE_INDEX_NAME

        self.embedding = EmbeddingGenerator()

        self.index = self._get_index()

    # ====================================================
    # Create / Connect Index
    # ====================================================

    def _get_index(self):

        indexes = [
            index["name"]
            for index in self.pc.list_indexes()
        ]

        if self.index_name not in indexes:

            self.pc.create_index(
                name=self.index_name,

                dimension=self.embedding.embedding_dimension(),

                metric="cosine",

                spec=ServerlessSpec(
                    cloud="aws",
                    region="us-east-1"
                )
            )

        return self.pc.Index(self.index_name)

    # ====================================================
    # Store Documents
    # ====================================================

    def add_documents(
        self,
        documents: List[Document],
        namespace: str = "hr-policy"
    ):

        texts = [
            doc.page_content
            for doc in documents
        ]

        vectors = self.embedding.embed_documents(
            texts
        )

        records = []

        for doc, vector in zip(documents, vectors):

            metadata = {

                "text": doc.page_content,

                "source": doc.metadata.get(
                    "source",
                    ""
                ),

                "page": doc.metadata.get(
                    "page",
                    0
                )

            }

            records.append(

                (

                    str(uuid.uuid4()),

                    vector,

                    metadata

                )

            )

        self.index.upsert(
            vectors=records,
            namespace=namespace
        )

        return {

            "message": "Documents uploaded successfully.",

            "total_documents": len(records)

        }

    # ====================================================
    # Search Similar Documents
    # ====================================================

    def similarity_search(
        self,
        query: str,
        namespace: str = "hr-policy",
        top_k: int = 5
    ):

        query_vector = self.embedding.embed_query(
            query
        )

        response = self.index.query(

            vector=query_vector,

            top_k=top_k,

            include_metadata=True,

            namespace=namespace

        )

        documents = []

        for match in response.matches:

            documents.append(

                {

                    "score": match.score,

                    "text": match.metadata.get(
                        "text"
                    ),

                    "source": match.metadata.get(
                        "source"
                    ),

                    "page": match.metadata.get(
                        "page"
                    )

                }

            )

        return documents

    # ====================================================
    # Delete Namespace
    # ====================================================

    def delete_namespace(
        self,
        namespace: str
    ):

        self.index.delete(
            delete_all=True,
            namespace=namespace
        )

        return {

            "message": f"{namespace} deleted successfully."

        }

    # ====================================================
    # Index Statistics
    # ====================================================

    def index_stats(self):

        return self.index.describe_index_stats()