import os
import requests
from dotenv import load_dotenv

load_dotenv()


def ask_llm(prompt: str) -> str:
    ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_model = os.getenv("OLLAMA_MODEL", "llama3.2")

    response = requests.post(
        f"{ollama_base_url}/api/generate",
        json={
            "model": ollama_model,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json().get("response", "")