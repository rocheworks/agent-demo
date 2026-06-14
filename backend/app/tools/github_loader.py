import tempfile
import subprocess
import shutil


def clone_repository(repo_url: str) -> str:

    temp_dir = tempfile.mkdtemp()

    subprocess.run(
        [
            "git",
            "clone",
            "--depth",
            "1",
            repo_url,
            temp_dir
        ],
        check=True
    )

    return temp_dir


def cleanup_repository(temp_dir: str):

    shutil.rmtree(
        temp_dir,
        ignore_errors=True
    )