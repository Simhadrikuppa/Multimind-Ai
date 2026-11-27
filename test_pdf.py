
from rag.document_loader import load_pdf

pdf_path = "sample.pdf"

documents = load_pdf(pdf_path)

print("PDF loaded successfully!")

print("Total pages:", len(documents))

print("\nFirst page content:")

print(documents[0].page_content[:1000])
