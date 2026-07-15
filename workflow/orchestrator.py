from pathlib import Path

from config import MODEL_NAME
from agents.repo_agent import RepositoryAgent
from agents.scanner_agent import ScannerAgent
from agents.planner_agent import PlannerAgent
from agents.context_agent import ContextAgent
from agents.review_agent import ReviewAgent
from agents.report_agent import ReportAgent


class WorkflowOrchestrator:

    def __init__(self):

        self.repository_agent = RepositoryAgent()

        self.scanner_agent = ScannerAgent()

        self.planner_agent = PlannerAgent()

        self.context_agent = ContextAgent()

        self.review_agent = ReviewAgent()

        self.report_agent = ReportAgent()

    def run(self, repo_url):

        print("\n" + "=" * 70)
        print("🚀 Starting Repository Analysis")
        print("=" * 70)

        repo_path = self.repository_agent.clone_repository(repo_url)

        if repo_path is None:
            print("❌ Unable to access repository.")
            return

        print("\n📂 Repository Ready")

        print("\n🔍 Scanning Repository...")

        repository_files = self.scanner_agent.scan_repository(
            repo_path
        )

        statistics = self.scanner_agent.repository_statistics(
            repository_files
        )

        repository_size = sum(
            file["size"] for file in repository_files
        )

        repository_size_mb = repository_size / (1024 * 1024)

        python_files = statistics["file_types"].get(".py", 0)

        print("\n" + "=" * 70)
        print("📊 Repository Statistics")
        print("=" * 70)

        print(f"📦 Repository Name : {Path(repo_path).name}")
        print(f"📁 Total Files     : {statistics['total_files']}")
        print(f"🐍 Python Files    : {python_files}")
        print(f"📄 Markdown Files  : {statistics['file_types'].get('.md', 0)}")
        print(f"🌐 HTML Files      : {statistics['file_types'].get('.html', 0)}")
        print(f"🎨 CSS Files       : {statistics['file_types'].get('.css', 0)}")
        print(f"💾 Repository Size : {repository_size_mb:.2f} MB")
        print(f"🤖 AI Model        : {MODEL_NAME}")

        print("=" * 70)

        print("\n📋 Selecting Important Files...")

        selected_files = self.planner_agent.prioritize_files(
            repository_files
        )

        print(
            f"\n📌 Selected Files : "
            f"{len(selected_files)} / {python_files}"
        )

        self.planner_agent.show_selected_files(
            selected_files
        )

        print("\n📖 Building Repository Context...")

        repository_context = self.context_agent.build_context(
            selected_files
        )

        if not repository_context.strip():

            print("❌ Repository context is empty.")

            return

        print("✅ Repository Context Ready")

        print("\n🤖 Analyzing Repository...\n")

        review = self.review_agent.review_repository(
            repository_context
        )

        if review["status"] != "Success":

            print("\n❌ Repository Analysis Failed\n")
            print(review["error"])

            return

        print("\n📝 Generating Report...")

        report_path = self.report_agent.generate_report(
            repo_name=Path(repo_path).name,
            repository_review=review["analysis"]
        )

        print("\n" + "=" * 70)
        print("🎉 Repository Analysis Completed Successfully")
        print("=" * 70)

        print(f"📦 Repository : {Path(repo_path).name}")
        print(f"📄 Report     : {report_path}")

        print("=" * 70)