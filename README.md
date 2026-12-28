# Intelligent Contract & Document Processing Platform

A Python-based project that aims to read contracts, extract important
terms with supporting evidence, compare contract versions, and prepare
review information for human legal reviewers.

## Project Status

Currently, the project is in Stage 0: Git and Project Foundations.

Implemented features:
- Sample NDA containing six numbered clauses.
- Python function to count numbered clauses.
- Unit tests for clause counting.
- Reusable NDA template with party-name placeholders.
- Python script to generate a contract from the template.
- GitHub Actions workflow for formatting and automated tests.

Future capabilities will be implemented in later stages.

## Important Disclaimer

This is not legal advice.

The platform is designed to assist human legal reviewers.
It does not independently approve, reject, or sign contracts.

## Technology Stack

- Python 3.12
- pytest
- Black
- Git and GitHub
- GitHub Actions

## Project Structure

```text
intelligent-contract-platform/
├── app/
├── reader/
│   └── clause_counter.py
├── scripts/
│   └── generate_contract.py
├── tests/
│   ├── test_clause_counter.py
│   └── test_contract_generator.py
├── data/
│   ├── sample_nda.txt
│   └── templates/
│       └── nda_template.txt
├── extract/
├── versions/
├── search/
├── agents/
├── mcp_server/
├── spark_jobs/
├── ui/
├── eval/
├── docs/
├── .github/
│   └── workflows/
│       └── ci.yml
├── README.md
├── requirements.txt
├── .gitignore
└── CHANGELOG.md
```

## Prerequisites

- Python 3.11 or newer
- Git
- pip

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/lpatel-dev/lalit-intelligent-contract-platform-training.git
cd intelligent-contract-platform
```

### 2. Create a virtual environment

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install development tools

```bash
python -m pip install --upgrade pip
python -m pip install pytest black
```

### 4. Run automated tests

```bash
python -m pytest -v
```

### 5. Check Python formatting

```bash
python -m black --check .
```

### 6. Generate a sample contract

```bash
python scripts/generate_contract.py
```

The generated contract is written to:

```text
data/generated/sample_nda_generated.txt
```

## Continuous Integration

GitHub Actions automatically runs:
- Black formatting checks.
- pytest unit tests.

The workflow runs on pushes and pull requests.

## Development Workflow

1. Update your local main branch.
2. Create a feature branch.
3. Make a small change.
4. Run tests and formatting checks.
5. Commit and push your changes.
6. Open a pull request.
7. Review CI results before merging.

## Project Roadmap

- Stage 0: Git and project foundations.
- Stage 1: Python document processing.
- Stage 2: FastAPI.
- Stage 3: PySpark.
- Stage 4: Generative AI fundamentals.
- Stage 5: Retrieval-Augmented Generation.
- Stage 6: Agents and MCP.
- Stage 7: Fine-tuning and optimization.
