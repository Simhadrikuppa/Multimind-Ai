
from typing import TypedDict


class MultiMindState(TypedDict):

    # User question
    question: str

    # Previous conversation history
    chat_history: str

    # Retrieved information from uploaded PDF
    document_context: str

    # Three expert analyses
    technical_analysis: str
    career_analysis: str
    critical_analysis: str

    # Final combined answer
    final_answer: str
