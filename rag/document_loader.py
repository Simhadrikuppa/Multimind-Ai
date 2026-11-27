
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader


def load_pdf(file_path):

    """
    Load text content from a PDF file.
    """

    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    if pdf_path.suffix.lower() != ".pdf":
        raise ValueError("Please upload a PDF file.")

    loader = PyPDFLoader(str(pdf_path))

    documents = loader.load()

    if not documents:
        raise ValueError("No content found in this PDF.")

    return documents
