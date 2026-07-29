"""
=========================================================
Document Retrieval
AI HR Copilot
=========================================================
"""

from typing import List

from langchain_core.documents import Document

from app.rag.pinecone_store import PineconeStore


class DocumentRetrieval:
    """
    Retrieve relevant HR policy chunks
    from Pinecone.
    """

    def __init__(self):

        self.vector_store = PineconeStore()

    # =====================================================
    # Retrieve Similar Documents
    # =====================================================

    def retrieve(
        self,
        query: str,
        namespace: str = "hr-policy",
        top_k: int = 5
    ) -> List[Document]:

        response = self.vector_store.similarity_search(
            query=query,
            namespace=namespace,
            top_k=top_k
        )

        documents = []

        for item in response:

            documents.append(

                Document(

                    page_content=item["text"],

                    metadata={

                        "score": item["score"],

                        "source": item["source"],

                        "page": item["page"]

                    }

                )

            )

        return documents

    # =====================================================
    # Retrieve Context
    # =====================================================

    def get_context(
        self,
        query: str,
        namespace: str = "hr-policy",
        top_k: int = 5
    ) -> str:

        docs = self.retrieve(
            query=query,
            namespace=namespace,
            top_k=top_k
        )

        context = "\n\n".join(

            [

                doc.page_content

                for doc in docs

            ]

        )

        return context

    # =====================================================
    # Retrieve Sources
    # =====================================================

    def get_sources(
        self,
        query: str,
        namespace: str = "hr-policy",
        top_k: int = 5
    ):

        docs = self.retrieve(
            query=query,
            namespace=namespace,
            top_k=top_k
        )

        sources = []

        for doc in docs:

            sources.append(

                {

                    "source": doc.metadata.get(
                        "source"
                    ),

                    "page": doc.metadata.get(
                        "page"
                    ),

                    "score": round(
                        doc.metadata.get(
                            "score",
                            0
                        ),
                        4
                    )

                }

            )

        return sources

    # =====================================================
    # Retrieve with Metadata
    # =====================================================

    def retrieve_with_metadata(
        self,
        query: str,
        namespace: str = "hr-policy",
        top_k: int = 5
    ):

        docs = self.retrieve(
            query=query,
            namespace=namespace,
            top_k=top_k
        )

        results = []

        for doc in docs:

            results.append(

                {

                    "content": doc.page_content,

                    "metadata": doc.metadata

                }

            )

        return results

    # =====================================================
    # Preview Retrieval
    # =====================================================

    def preview(
        self,
        query: str,
        namespace: str = "hr-policy",
        top_k: int = 3
    ):

        docs = self.retrieve(
            query=query,
            namespace=namespace,
            top_k=top_k
        )

        print("=" * 80)
        print("Retrieved Documents")
        print("=" * 80)

        for index, doc in enumerate(docs, start=1):

            print(f"\nDocument {index}")

            print("-" * 80)

            print(doc.page_content[:500])

            print("\nMetadata")

            print(doc.metadata)

            print("\n")