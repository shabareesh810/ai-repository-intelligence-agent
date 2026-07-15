import os
from pathlib import Path
from collections import Counter


class ScannerAgent:

    IGNORE_DIRS = {
        ".git",
        ".github",
        "__pycache__",
        "venv",
        "node_modules",
        ".idea",
        ".vscode"
    }

    IGNORE_FILES = {
        ".DS_Store"
    }

    IMPORTANT_FILES = {
        "main.py",
        "app.py",
        "manage.py",
        "__init__.py",
        "settings.py",
        "config.py",
        "models.py",
        "routes.py",
        "views.py"
    }

    def scan_repository(self, repo_path):

        repository_files = []

        for root, dirs, files in os.walk(repo_path):

            dirs[:] = [
                d for d in dirs
                if d not in self.IGNORE_DIRS
            ]

            for file in files:

                if file in self.IGNORE_FILES:
                    continue

                full_path = os.path.join(root, file)

                try:

                    file_info = {
                        "name": file,
                        "path": full_path,
                        "extension": Path(file).suffix,
                        "size": os.path.getsize(full_path),
                        "folder": root
                    }

                    repository_files.append(file_info)

                except Exception as e:

                    print(f"Error reading {full_path}")
                    print(e)

        return repository_files

    def repository_statistics(self, repository_files):

        extension_counter = Counter()

        total_size = 0

        largest_file = None

        smallest_file = None

        for file in repository_files:

            extension_counter[file["extension"]] += 1

            total_size += file["size"]

            if largest_file is None or file["size"] > largest_file["size"]:
                largest_file = file

            if smallest_file is None or file["size"] < smallest_file["size"]:
                smallest_file = file

        return {
            "total_files": len(repository_files),
            "total_size": total_size,
            "file_types": dict(extension_counter),
            "largest_file": largest_file,
            "smallest_file": smallest_file
        }

    def python_files(self, repository_files):

        return [
            file
            for file in repository_files
            if file["extension"] == ".py"
        ]

    def important_python_files(self, repository_files):

        important = [
            file
            for file in repository_files
            if file["name"] in self.IMPORTANT_FILES
        ]

        if not important:
            important = self.python_files(repository_files)

        return important[:10]