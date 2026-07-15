from config import IMPORTANT_FILES, MAX_FILES_TO_REVIEW, MAX_FILE_SIZE


class PlannerAgent:

    SKIP_FILES = {
        "__init__.py",
        "conftest.py",
        "setup.py"
    }

    SKIP_DIRS = {
        "tests",
        "test",
        "docs",
        "examples",
        "migrations",
        "__pycache__",
        ".git"
    }

    KEYWORD_SCORES = {
        "model": 40,
        "route": 40,
        "view": 40,
        "config": 35,
        "service": 35,
        "controller": 35,
        "database": 35,
        "manager": 30,
        "handler": 30,
        "helper": 15,
        "util": 10
    }

    def __init__(self):
        self.important_files = IMPORTANT_FILES
        self.max_files = MAX_FILES_TO_REVIEW

    def calculate_score(self, file):

        score = 0

        if file["extension"] == ".py":
            score += 20

        if file["name"] in self.important_files:
            score += 100

        name = file["name"].lower()

        for keyword, weight in self.KEYWORD_SCORES.items():
            if keyword in name:
                score += weight

        score += min(file["size"] // 1000, 30)

        return score

    def prioritize_files(self, repository_files):

        scored_files = []

        for file in repository_files:

            if file["extension"] != ".py":
                continue

            if file["name"] in self.SKIP_FILES:
                continue

            folder = file["folder"].lower()

            if any(skip in folder for skip in self.SKIP_DIRS):
                continue

            if file["size"] > MAX_FILE_SIZE:
                continue

            file["score"] = self.calculate_score(file)

            scored_files.append(file)

        scored_files.sort(
            key=lambda file: file["score"],
            reverse=True
        )

        return scored_files[:self.max_files]

    def show_selected_files(self, files):

        print("\n" + "=" * 70)
        print("📋 Selected Files For Repository Analysis")
        print("=" * 70)

        if not files:
            print("No suitable Python files found.")
            print("=" * 70)
            return

        for index, file in enumerate(files, start=1):

            size_kb = round(file["size"] / 1024, 2)

            print(
                f"{index:02d}. "
                f"{file['name']:<30}"
                f"Score: {file['score']:<3} "
                f"Size: {size_kb:>6} KB"
            )

        print("=" * 70)
        print(f"Selected {len(files)} file(s) for repository analysis.")
        print("=" * 70)