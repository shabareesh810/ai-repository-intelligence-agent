APP_NAME = "AI Repository Intelligence Agent"

VERSION = "3.1.0"

MODEL_NAME = "gemini-2.5-flash"

WORKSPACE = "repositories"

REPORT_FOLDER = "reports"

REPORT_NAME = "REPORT.md"

MAX_FILES_TO_REVIEW = 10

MAX_FILE_SIZE = 100000

IGNORE_DIRS = {
    ".git",
    ".github",
    "__pycache__",
    "venv",
    "node_modules",
    ".idea",
    ".vscode",
    "tests",
    "test",
    "docs",
    "examples",
    "migrations"
}

IGNORE_FILES = {
    ".DS_Store",
    "__init__.py",
    "conftest.py",
    "setup.py"
}

IMPORTANT_FILES = {
    "main.py",
    "app.py",
    "manage.py",
    "settings.py",
    "config.py",
    "models.py",
    "routes.py",
    "views.py",
    "controller.py",
    "service.py",
    "database.py"
}

KEYWORD_SCORES = {
    "main": 100,
    "app": 100,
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