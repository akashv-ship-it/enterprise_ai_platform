from pypdf import PdfReader
from docx import Document
from pathlib import Path


class DocumentExtractor:

    def extract_text(self, file_path):

        file_path = Path(file_path)

        if not file_path.exists():
            raise FileNotFoundError("Document not found")

        extension = file_path.suffix.lower()

        if extension == ".pdf":
            reader = PdfReader(str(file_path))
            return "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif extension == ".docx":
            document = Document(str(file_path))
            return "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
            )

        elif extension == ".txt":
            return file_path.read_text(encoding="utf-8")

        else:
            raise ValueError("Unsupported document format")