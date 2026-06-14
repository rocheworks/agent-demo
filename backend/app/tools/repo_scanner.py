from pathlib import Path

ALLOWED_EXTENSIONS = {
    ".java", ".py", ".js", ".ts", ".html", ".css",
    ".md", ".json", ".yml", ".yaml", ".xml", ".sql", ".properties"
}

IGNORE_DIRS = {
    ".git", ".venv", "venv", "env", "node_modules", "target", "build", "dist",
    ".idea", ".vscode", ".pytest_cache", "site-packages",".mypy_cache", "__pycache__"
}

def scan_repository(repo_path: str, keyword: str | None = None) -> list[dict]:
    results = []
    root = Path(repo_path)

    for file_path in root.rglob("*"):
        if any(part in IGNORE_DIRS for part in file_path.parts):
            continue

        if file_path.is_file() and file_path.suffix in ALLOWED_EXTENSIONS:
            try:
                content = file_path.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue

            if keyword:
                if keyword.lower() not in content.lower():
                    continue

            results.append({
                "file": str(file_path.relative_to(root)),
                "content": content[:4000]
            })

    return results