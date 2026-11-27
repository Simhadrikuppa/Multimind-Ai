from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=True)


def answer_question(vector_store, question):

    # Step 1: Retrieve relevant chunks
    results = vector_store.similarity_search(
        question,
        k=3
    )

    # Step 2: Combine retrieved text
    context = "\n\n".join(
        document.page_content for document in results
    )

    # Step 3: Initialize Groq LLM
    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        api_key=os.getenv("GROQ_API_KEY"),
        temperature=0.3,
        max_tokens=500
    )

    # Step 4: Create prompt
    prompt = f"""
    Answer the question using the context below.

    If the answer is not available in the context,
    clearly say that the PDF does not contain the information.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    # Step 5: Generate answer
    response = llm.invoke(prompt)

    return response.content