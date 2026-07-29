"""
=========================================================
Document Loader
AI HR Copilot
=========================================================
"""

import os
from typing import List

from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader
)


class DocumentLoader:
    """
    Load HR policy documents for RAG.
    Supports:
        - PDF
        - DOCX
        - TXT
    """

    @staticmethod
    def load_document(file_path: str) -> List[Document]:
        """
        Automatically detect the file type
        and load the document.

        Args:
            file_path (str)

        Returns:
            List[Document]
        """

        if not os.path.exists(file_path):
            raise FileNotFoundError(
                f"File not found : {file_path}"
            )

        extension = os.path.splitext(file_path)[1].lower()

        if extension == ".pdf":
            loader = PyPDFLoader(file_path)

        elif extension == ".docx":
            loader = Docx2txtLoader(file_path)

        elif extension == ".txt":
            loader = TextLoader(
                file_path,
                encoding="utf-8"
            )

        else:
            raise ValueError(
                f"Unsupported file type : {extension}"
            )

        documents = loader.load()

        return documents

    @staticmethod
    def load_multiple_documents(
        folder_path: str
    ) -> List[Document]:
        """
        Load every supported document
        inside a folder.

        Args:
            folder_path

        Returns:
            List[Document]
        """

        all_documents = []

        if not os.path.exists(folder_path):
            raise FileNotFoundError(
                f"Folder not found : {folder_path}"
            )

        for filename in os.listdir(folder_path):

            file_path = os.path.join(
                folder_path,
                filename
            )

            if os.path.isfile(file_path):

                try:

                    docs = DocumentLoader.load_document(
                        file_path
                    )

                    all_documents.extend(docs)

                except Exception as e:

                    print(
                        f"Skipping {filename} : {e}"
                    )

        return all_documents

    @staticmethod
    def get_total_pages(
        documents: List[Document]
    ) -> int:
        """
        Returns total pages loaded.
        """

        return len(documents)

    @staticmethod
    def preview_document(
        documents: List[Document],
        characters: int = 500
    ) -> str:
        """
        Preview first few characters.
        """

        if not documents:
            return ""

        return documents[0].page_content[:characters]