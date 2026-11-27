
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


# Critical Thinker Agent
def critical_expert(question, chat_history="", document_context=""):

    prompt = f"""
    You are a Senior Critical Thinker.

    Analyze the user's question carefully.
    Do not simply agree with the user.
    Think logically and identify possible problems.

    Previous Conversation:
    {chat_history[:800] if chat_history else "No previous conversation available."}

    PDF DOCUMENT CONTEXT:
    {document_context[:2000] if document_context else "No PDF document uploaded."}

    Current User Question:
    {question}

    Important Instructions:
    - Use previous conversation when relevant.
    - Understand follow-up questions using conversation context.
    - Identify risks and limitations.
    - Provide realistic suggestions.
    - If the question is unrelated to previous messages,
      answer independently.
    - Use PDF context when it is relevant.
    - Do not invent facts from the PDF.
    - Clearly mention when the PDF does not provide enough information.

    Focus on:
    1. Potential problems
    2. Risks and limitations
    3. Challenges
    4. Alternative solutions
    5. Practical recommendations

    Provide a clear and balanced answer using simple English.
    """

    response = llm.invoke(prompt)

    return response.content
