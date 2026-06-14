from app.state import AgentState
from app.llm_brain import ask_llm


def reasoning_node(state: AgentState) -> AgentState:
    prompt = f"""
You are a repository analysis agent.

User question:
{state.question}

Repository evidence:
{state.evidence}

Answer clearly using the repository evidence.
If the evidence contains file names or snippets, mention them.
If the answer is general and not found in repo evidence, say that clearly.
"""

    state.answer = ask_llm(prompt)

    return state