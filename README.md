# 🤖 AI Repository Intelligence Agent

> An AI-powered multi-agent system that analyzes GitHub repositories, understands their architecture, and generates professional engineering reports using Google Gemini.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Gemini](https://img.shields.io/badge/Google-Gemini%202.5%20Flash-orange)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-3.1.0-blue)

---

# 📌 Overview

AI Repository Intelligence Agent is an intelligent software engineering assistant that automatically analyzes GitHub repositories and generates a comprehensive engineering report.

Instead of reviewing files individually, the system intelligently selects the most important source files, builds a repository context, and performs a single AI-powered analysis to understand the entire project.

---

# ✨ Features

- Clone public GitHub repositories
- Intelligent repository scanning
- Automatic important file selection
- Context-aware repository analysis
- AI-powered architecture understanding
- Design pattern identification
- Code quality assessment
- Refactoring suggestions
- Security observations
- Interview question generation
- Learning roadmap generation
- Automatic Markdown report generation

---

# 🏗 Architecture

```
                User
                  │
                  ▼
               main.py
                  │
                  ▼
        WorkflowOrchestrator
                  │
 ┌────────────────┼────────────────┐
 ▼                ▼                ▼
RepositoryAgent ScannerAgent PlannerAgent
                                     │
                                     ▼
                              ContextAgent
                                     │
                                     ▼
                               ReviewAgent
                                     │
                                     ▼
                               Gemini 2.5 Flash
                                     │
                                     ▼
                               ReportAgent
                                     │
                                     ▼
                                REPORT.md
```

---

# 📂 Project Structure

```
ai-repository-intelligence-agent/

├── agents/
│   ├── context_agent.py
│   ├── planner_agent.py
│   ├── repo_agent.py
│   ├── report_agent.py
│   ├── review_agent.py
│   └── scanner_agent.py
│
├── prompts/
│   └── review_prompt.py
│
├── workflow/
│   └── orchestrator.py
│
├── reports/
│
├── repositories/
│
├── config.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙ Technologies Used

- Python 3.12
- Google Gemini 2.5 Flash
- GitPython
- python-dotenv
- pathlib
- Object-Oriented Programming
- Prompt Engineering
- Multi-Agent Architecture

---

# 🧠 Multi-Agent Workflow

### 1️⃣ Repository Agent

- Validates GitHub URL
- Clones repository
- Manages repository workspace

---

### 2️⃣ Scanner Agent

- Scans repository
- Collects metadata
- Counts files
- Identifies file types

---

### 3️⃣ Planner Agent

- Scores Python files
- Selects the most important files
- Avoids unnecessary files

---

### 4️⃣ Context Agent

- Reads selected files
- Builds repository context
- Prevents context overflow

---

### 5️⃣ Review Agent

Uses Google Gemini to analyze:

- Repository architecture
- Design patterns
- Algorithms
- Code quality
- Security
- Performance
- Learning roadmap
- Interview questions

---

### 6️⃣ Report Agent

Generates a professional

```
REPORT.md
```

containing the complete repository analysis.

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-repository-intelligence-agent.git
```

Move into the project

```bash
cd ai-repository-intelligence-agent
```

Create virtual environment

```bash
python3 -m venv venv
```

Activate

macOS/Linux

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Configure API Key

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=YOUR_API_KEY
```

---

# ▶ Usage

Run

```bash
python3 main.py
```

Enter a GitHub repository URL

Example

```
https://github.com/psf/requests
```

---

# 📄 Example Output

```
======================================================================
🤖 AI Repository Intelligence Agent
Version 3.1.0
======================================================================

Repository Name : requests

Python Files : 37

Selected Files : 10

Repository Context Built

Analyzing Repository...

Generating REPORT.md

Analysis Completed Successfully
```

---

# 📊 Generated Report Includes

- Repository Overview
- Architecture Analysis
- Folder Structure
- Design Patterns
- Algorithms
- Code Quality
- Security Review
- Performance Analysis
- Refactoring Suggestions
- Interview Questions
- Learning Roadmap
- Repository Score

---

# 🎯 Use Cases

- Software Engineering
- AI-assisted Code Review
- Repository Onboarding
- Learning Open Source Projects
- Technical Interview Preparation
- Architecture Analysis

---

# 🚀 Future Roadmap

### Version 4

- LangGraph Integration
- Streamlit Dashboard
- GitHub API Integration
- Pull Request Review
- Repository Visualization
- Multi-Model Support
- Parallel Processing
- Repository Dependency Graph
- AI Chat with Repository

---

# 🤝 Contributing

Contributions, issues, and feature requests are welcome.

Feel free to fork the repository and submit a Pull Request.

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Sai Shabareesh**

B.Tech Artificial Intelligence & Machine Learning

Passionate about AI Engineering, LLMs, Agentic AI, and Software Development.

GitHub: https://github.com/YOUR_USERNAME

LinkedIn: https://linkedin.com/in/YOUR_PROFILE