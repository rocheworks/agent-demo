from app.state import AgentState
from app.tools.github_loader import cleanup_repository


def cleanup_node(state: AgentState) -> AgentState:
    if state.temp_repo_path:
        cleanup_repository(state.temp_repo_path)

    return state