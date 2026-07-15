from pathlib import Path
from datetime import datetime

from config import REPORT_FOLDER, REPORT_NAME, APP_NAME, VERSION


class ReportAgent:

    def __init__(self):

        self.report_folder = Path(REPORT_FOLDER)

        self.report_folder.mkdir(exist_ok=True)

    def generate_report(
        self,
        repo_name,
        repository_review
    ):

        report_path = self.report_folder / REPORT_NAME

        report = f"""# 🤖 {APP_NAME}

**Version:** {VERSION}

**Repository:** {repo_name}

**Generated On:** {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

---

{repository_review}
"""

        with open(
            report_path,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(report)

        return report_path