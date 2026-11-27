
from graph.workflow import multimind_graph

# User question
question = "I am a fresher. What should I learn to become a GenAI Developer?"

# Initial state
initial_state = {
    "question": question,
    "technical_analysis": "",
    "career_analysis": "",
    "critical_analysis": "",
    "final_answer": ""
}

# Run complete LangGraph workflow
result = multimind_graph.invoke(initial_state)

# Display final answer
print("\n========== MULTIMIND AI ==========\n")
print(result["final_answer"])
