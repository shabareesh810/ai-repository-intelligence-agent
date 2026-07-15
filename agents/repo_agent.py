from git import Repo
from pathlib import Path
import shutil


class RepositoryAgent:
    def __init__(self, workspace="repositories"):
        self.workspace = Path(workspace)
        self.workspace.mkdir(exist_ok=True)

    def clone_repository(self, repo_url: str):
        """
        Clone a GitHub repository into the local workspace.
        """

        repo_name = repo_url.rstrip("/").split("/")[-1]
        clone_path = self.workspace / repo_name

        # Remove old copy if it exists
        if clone_path.exists():
            shutil.rmtree(clone_path)

        print(f"\n📥 Cloning repository: {repo_name}")

        Repo.clone_from(repo_url, clone_path)

        print("✅ Clone completed!")

        return clone_path