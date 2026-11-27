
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
    temperature=0.5,
    max_tokens=800
)


# Synthesizer Agent
def synthesizer(
    question,
    technical_analysis,
    career_analysis,
    critical_analysis,
    chat_history="",
    document_context=""
):

    prompt = f"""
    You are the final answer synthesizer in MultiMind AI.

    Your job is to combine the analysis from three experts
    into one clear and useful answer.

    Previous Conversation:
    {chat_history[:800] if chat_history else "No previous conversation available."}

    PDF DOCUMENT CONTEXT:
    {document_context[:2000] if document_context else "No PDF document uploaded."}

    Current User Question:
    {question[:1000]}

    Technical Expert Analysis:
    {technical_analysis[:1500]}

    Career Expert Analysis:
    {career_analysis[:1500]}

    Critical Thinker Analysis:
    {critical_analysis[:1500]}

    Instructions:
    1. Consider the previous conversation when relevant.
    2. Combine all three expert perspectives.
    3. Avoid unnecessary repetition.
    4. Include practical suggestions.
    5. Explain clearly using simple English.
    6. Answer follow-up questions in the context of
       the previous conversation.
    7. Do not invent facts or unsupported information.
    8. Use PDF context when it is relevant to the question.
    9. Clearly identify information that is not supported by the PDF.

    Generate one well-structured final answer.
    """

    response = llm.invoke(prompt)

    return response.content
