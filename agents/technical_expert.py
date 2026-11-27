
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from pathlib import Path
import os


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env", override=True)


# Get Groq API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")


# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=api_key,
    temperature=0.7,
    max_tokens=600
)


# Technical Expert Agent
def technical_expert(question, chat_history="", document_context=""):

    prompt = f"""
    You are a Senior Technical Expert.

    Your responsibility is to analyze the user's question
    from a technical perspective.

    Previous Conversation:
    {chat_history[:800] if chat_history else "No previous conversation available."}

    PDF DOCUMENT CONTEXT:
    {document_context[:2000] if document_context else "No PDF document uploaded."}

    Current User Question:
    {question}

    Important Instructions:
    - Use previous conversation when relevant.
    - Understand follow-up questions using conversation context.
    - Do not repeat previous answers unnecessarily.
    - If the question is unrelated to previous messages,
      answer the new question independently.
    - Use PDF context when it is relevant to the question.
    - Do not invent information that is not present in the PDF.
    - If PDF information is insufficient, clearly mention that.

    Focus on:
    1. Technical skills
    2. Technologies required
    3. Advantages
    4. Technical challenges
    5. Practical implementation

    Provide a clear, accurate and detailed answer
    using simple English and practical examples.
    """

    response = llm.invoke(prompt)

    return response.content
