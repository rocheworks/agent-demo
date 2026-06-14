from app.state import AgentState
from app.tools.repo_scanner import scan_repository

def priority_score(item):
    file = item["file"].lower()
    if "readme" in file:
        return 0
    if "main.py" in file:
        return 1
    if "workflow.py" in file:
        return 2
    if "state.py" in file:
        return 3
    if "llm_brain.py" in file:
        return 4
    if "/agents/" or "\\agents\\" in file:
        return 5
    if "/tools/" or "\\tools\\" in file:
        return 6
    if "index.html" in file:
        return 7
    if "main.js" in file:
        return 8
    return 99


def repository_scanner_node(state: AgentState) -> AgentState:
    files = scan_repository(state.temp_repo_path)
    files = sorted(files, key=priority_score)
    state.files_scanned = [item["file"] for item in files[:20]]

    state.evidence = "\n\n".join(
        f"File: {item['file']}\nContent:\n{item['content']}"
        for item in files[:20]
    )

    return state