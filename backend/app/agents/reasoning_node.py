from app.state import AgentState
from app.llm_brain import ask_llm


def reasoning_node(state: AgentState) -> AgentState:
    prompt = f"""
You are a repository analysis agent.

User question:
{state.question}

Your task:
1. Understand the purpose of the repository.
2. Use the repository evidence below.
3. If the question asks for a summary, summarize the overall project purpose.
4. Do not focus on one random utility class unless it is central to the project.
5. Mention important files that support your answer.

Repository evidence:
{state.evidence}

Answer clearly using the repository evidence.
If the evidence contains file names or snippets, mention them.
If the answer is general and not found in repo evidence, say that clearly.
"""

    state.answer = ask_llm(prompt)

    return state