"""
=========================================================
Document Splitter
AI HR Copilot
=========================================================
"""

from typing import List

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


class DocumentSplitter:
    """
    Splits HR policy documents into smaller chunks
    for embedding and semantic search.
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                ""
            ]
        )

    def split_documents(
        self,
        documents: List[Document]
    ) -> List[Document]:
        """
        Split loaded documents into chunks.

        Args:
            documents: List of LangChain Documents

        Returns:
            List[Document]
        """

        chunks = self.text_splitter.split_documents(
            documents
        )

        return chunks

    def split_text(
        self,
        text: str
    ) -> List[Document]:
        """
        Split raw text into chunks.

        Args:
            text (str)

        Returns:
            List[Document]
        """

        return self.text_splitter.create_documents(
            [text]
        )

    @staticmethod
    def chunk_statistics(
        chunks: List[Document]
    ) -> dict:
        """
        Returns chunk statistics.
        """

        if not chunks:
            return {
                "total_chunks": 0,
                "average_chunk_size": 0,
                "largest_chunk": 0,
                "smallest_chunk": 0
            }

        sizes = [
            len(chunk.page_content)
            for chunk in chunks
        ]

        return {
            "total_chunks": len(chunks),
            "average_chunk_size": sum(sizes) // len(sizes),
            "largest_chunk": max(sizes),
            "smallest_chunk": min(sizes)
        }

    @staticmethod
    def preview_chunks(
        chunks: List[Document],
        limit: int = 3
    ):
        """
        Print first few chunks.
        """

        for i, chunk in enumerate(chunks[:limit], start=1):

            print("=" * 70)
            print(f"Chunk {i}")
            print("=" * 70)

            print(chunk.page_content[:500])

            print("\nMetadata:")
            print(chunk.metadata)

            print("\n")