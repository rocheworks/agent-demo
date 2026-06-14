from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.state import AgentState
from app.workflow import run_repository_agent


app = FastAPI(title="GitHub Repository Agent")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskRequest(BaseModel):
    repoUrl: str
    question: str
    keyword: str | None = None


@app.get("/")
def health_check():
    return {
        "status": "GitHub Repository Agent backend running"
    }


@app.post("/ask")
def ask_agent(request: AskRequest):
    state = AgentState(
        repo_url=request.repoUrl,
        question=request.question,
        keyword=request.keyword
    )

    final_state = run_repository_agent(state)

    return {
        "answer": final_state.answer,
        "filesScanned": final_state.files_scanned
    }