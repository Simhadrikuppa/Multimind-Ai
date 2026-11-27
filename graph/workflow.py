
from langgraph.graph import StateGraph, START, END

from graph.state import MultiMindState

from agents.technical_expert import technical_expert
from agents.career_expert import career_expert
from agents.critical_expert import critical_expert
from agents.synthesizer import synthesizer


# Technical Expert Node
def technical_node(state: MultiMindState):

    result = technical_expert(
        question=state["question"],
        chat_history=state.get("chat_history", ""),
        document_context=state.get("document_context", "")
    )

    return {"technical_analysis": result}


# Career Expert Node
def career_node(state: MultiMindState):

    result = career_expert(
        question=state["question"],
        chat_history=state.get("chat_history", ""),
        document_context=state.get("document_context", "")
    )

    return {"career_analysis": result}


# Critical Thinker Node
def critical_node(state: MultiMindState):

    result = critical_expert(
        question=state["question"],
        chat_history=state.get("chat_history", ""),
        document_context=state.get("document_context", "")
    )

    return {"critical_analysis": result}


# Synthesizer Node
def synthesizer_node(state: MultiMindState):

    result = synthesizer(
        question=state["question"],
        technical_analysis=state["technical_analysis"],
        career_analysis=state["career_analysis"],
        critical_analysis=state["critical_analysis"],
        chat_history=state.get("chat_history", ""),
        document_context=state.get("document_context", "")
    )

    return {"final_answer": result}


# Create LangGraph Workflow
builder = StateGraph(MultiMindState)


# Add Nodes
builder.add_node("technical", technical_node)
builder.add_node("career", career_node)
builder.add_node("critical", critical_node)
builder.add_node("synthesizer", synthesizer_node)


# Define Workflow Edges
builder.add_edge(START, "technical")
builder.add_edge("technical", "career")
builder.add_edge("career", "critical")
builder.add_edge("critical", "synthesizer")
builder.add_edge("synthesizer", END)


# Compile Workflow
multimind_graph = builder.compile()
