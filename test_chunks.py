from rag.document_loader import load_pdf
from rag.text_splitter import split_documents

# Step 1: Load PDF
documents = load_pdf("sample.pdf")

# Step 2: Split PDF text into chunks
chunks = split_documents(documents)

# Step 3: Display results
print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i + 1} ---")
    print(chunk.page_content)