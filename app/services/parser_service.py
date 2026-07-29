import fitz
from docx import Document


class ResumeParser:

    @staticmethod
    def parse_pdf(file_path: str) -> str:
        """
        Extract text from a PDF file.
        """
        text = ""

        try:
            pdf = fitz.open(file_path)

            for page in pdf:
                text += page.get_text()

            pdf.close()

            return text.strip()

        except Exception as e:
            raise Exception(f"Unable to parse PDF: {str(e)}")

    @staticmethod
    def parse_docx(file_path: str) -> str:
        """
        Extract text from a DOCX file.
        """
        try:
            document = Document(file_path)

            text = "\n".join(
                paragraph.text for paragraph in document.paragraphs
            )

            return text.strip()

        except Exception as e:
            raise Exception(f"Unable to parse DOCX: {str(e)}")

    @staticmethod
    def parse_resume(file_path: str) -> str:
        """
        Detect file type and parse accordingly.
        """
        if file_path.lower().endswith(".pdf"):
            return ResumeParser.parse_pdf(file_path)

        elif file_path.lower().endswith(".docx"):
            return ResumeParser.parse_docx(file_path)

        else:
            raise Exception("Unsupported file format. Only PDF and DOCX are allowed.")