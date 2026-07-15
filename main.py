from config import APP_NAME, VERSION
from workflow.orchestrator import WorkflowOrchestrator


def main():

    print("=" * 70)
    print(f"🤖 {APP_NAME}")
    print(f"Version {VERSION}")
    print("=" * 70)

    repo_url = input("\nEnter GitHub Repository URL: ").strip()

    if not repo_url:

        print("❌ Repository URL cannot be empty.")

        return

    workflow = WorkflowOrchestrator()

    workflow.run(repo_url)


if __name__ == "__main__":
    main()