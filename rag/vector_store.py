
from pathlib import Path

from langchain_community.vectorstores import FAISS
from rag.embeddings import get_embedding_model


# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# FAISS storage location
INDEX_PATH = BASE_DIR / "faiss_index"


def create_vector_store(chunks):

    embeddings = get_embedding_model()

    vector_store = FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

    return vector_store


def save_vector_store(vector_store):

    vector_store.save_local(str(INDEX_PATH))

    print("FAISS database saved successfully!")


def load_vector_store():

    embeddings = get_embedding_model()

    if not INDEX_PATH.exists():
        raise FileNotFoundError("FAISS index not found.")

    vector_store = FAISS.load_local(
        str(INDEX_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )

    print("FAISS database loaded successfully!")

    return vector_store


def search_documents(vector_store, question, k=2):

    results = vector_store.similarity_search(
        question,
        k=k
    )

    return results
