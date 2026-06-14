from app.state import AgentState
from app.tools.repo_scanner import scan_repository


def repository_scanner_node(state: AgentState) -> AgentState:
    files = scan_repository(state.temp_repo_path)

    state.files_scanned = [item["file"] for item in files[:20]]

    state.evidence = "\n\n".join(
        f"File: {item['file']}\nContent:\n{item['content']}"
        for item in files[:20]
    )

    return state