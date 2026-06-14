from app.state import AgentState
from app.tools.github_loader import clone_repository


def repository_loader_node(state: AgentState) -> AgentState:
    state.temp_repo_path = clone_repository(state.repo_url)
    return state