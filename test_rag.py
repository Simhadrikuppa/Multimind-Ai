from rag.document_loader import load_pdf
from rag.text_splitter import split_documents
from rag.vector_store import create_vector_store
from rag.rag_chain import answer_question

documents = load_pdf("sample.pdf")

chunks = split_documents(documents)

vector_store = create_vector_store(chunks)

question = "Who is the Prime Minister of India?"

answer = answer_question(vector_store, question)

print("\nUser Question:", question)
print("\nMultiMind AI Answer:")
print(answer)