from app.agents.repository_loader_node import repository_loader_node
from app.agents.repository_scanner_node import repository_scanner_node
from app.agents.reasoning_node import reasoning_node
from app.agents.cleanup_node import cleanup_node


def run_repository_agent(
    state
):

    state = repository_loader_node(
        state
    )

    state = repository_scanner_node(
        state
    )

    state = reasoning_node(
        state
    )

    state = cleanup_node(
        state
    )

    return state