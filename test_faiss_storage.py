
from rag.document_loader import load_pdf
from rag.text_splitter import split_documents
from rag.vector_store import (
    create_vector_store,
    save_vector_store,
    load_vector_store,
    search_documents
)

# Step 1: Load PDF
documents = load_pdf("sample.pdf")

# Step 2: Split PDF
chunks = split_documents(documents)

# Step 3: Create FAISS database
vector_store = create_vector_store(chunks)

# Step 4: Save FAISS database
save_vector_store(vector_store)

# Step 5: Load saved FAISS database
loaded_store = load_vector_store()

# Step 6: Search
results = search_documents(
    loaded_store,
    "What is Python used for?"
)

print("\nRetrieved information:")

for result in results:
    print(result.page_content)
