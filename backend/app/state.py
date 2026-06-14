from pydantic import BaseModel
from typing import List, Optional


class AgentState(BaseModel):
    repo_url: str
    question: str
    keyword: Optional[str] = None
    temp_repo_path: Optional[str] = None
    files_scanned: List[str] = []
    evidence: str = ""
    answer: str = ""