"""
resume_parser.py
----------------
Extracts plain text from an uploaded resume file (PDF or DOCX)
so it can be fed into the crew as resume_text.
"""

from pypdf import PdfReader
from docx import Document
import io


def extract_text(uploaded_file) -> str:
    """
    uploaded_file: a Streamlit UploadedFile object.
    Returns extracted plain text.
    """
    name = uploaded_file.name.lower()

    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
        return text.strip()

    elif name.endswith(".docx"):
        doc = Document(io.BytesIO(uploaded_file.read()))
        text = "\n".join(p.text for p in doc.paragraphs)
        return text.strip()

    else:
        raise ValueError("Unsupported file type - please upload a PDF or DOCX.")