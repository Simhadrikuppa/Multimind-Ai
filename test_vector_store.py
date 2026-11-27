from rag.document_loader import load_pdf
from rag.text_splitter import split_documents
from rag.vector_store import create_vector_store, search_documents

# Step 1: Load PDF
documents = load_pdf("sample.pdf")

# Step 2: Split into chunks
chunks = split_documents(documents)

# Step 3: Create FAISS vector database
vector_store = create_vector_store(chunks)

print("FAISS vector database created successfully!")

# Step 4: Search for relevant information
question = "What is Python used for?"

results = search_documents(vector_store, question)

print("\nRelevant information:")

for i, result in enumerate(results):
    print(f"\nResult {i + 1}:")
    print(result.page_content)