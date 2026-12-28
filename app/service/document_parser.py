
import os
from PyPDF2 import PdfReader


def extract_text_from_pdf(file_path: str) -> dict:
    """Extract text, page count, and word count from a PDF."""

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    text = text.strip()

    return {
        "text": text,
        "page_count": len(reader.pages),
        "word_count": len(text.split())
    }


def extract_text_from_txt(file_path: str) -> dict:
    """Extract text, page count, and word count from a TXT file."""

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read().strip()

    return {
        "text": text,
        "page_count": 1,
        "word_count": len(text.split())
    }


def extract_text(file_path: str) -> dict:
    """
    Extract text from a PDF or TXT document.

    Returns:
        dict: Extracted text, page count, and word count.
    """

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_text_from_pdf(file_path)

    elif ext == ".txt":
        return extract_text_from_txt(file_path)

    else:
        raise ValueError(
            "Unsupported file type. Only PDF and TXT files are allowed."
        )
