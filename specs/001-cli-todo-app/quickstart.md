# Quickstart Guide: Phase 1: Python CLI Todo App

**Branch**: `001-cli-todo-app` | **Date**: 2025-12-11 | **Plan**: [plan.md](./plan.md)

This guide provides the steps to set up the development environment and run the application.

## 1. Setup Environment

### Prerequisites
- Python 3.12 or higher
- `uv` installed (`pip install uv`)

### Steps
1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Checkout the feature branch**:
    ```bash
    git checkout 001-cli-todo-app
    ```

3.  **Create and activate a virtual environment**:
    ```bash
    # Create the virtual environment
    python -m venv .venv

    # Activate it (Windows PowerShell)
    .venv\Scripts\Activate.ps1

    # Activate it (Linux/macOS)
    # source .venv/bin/activate
    ```

## 2. Install Dependencies

This project uses `uv` for dependency management. Currently, there are no external dependencies, but it is good practice to run the install command.

```bash
uv pip install -r requirements.txt
```
*(Note: `requirements.txt` may be empty for this phase).*

## 3. Run the Application

Execute the main script to start the Todo App:

```bash
python src/main.py
```

You will be greeted with a menu of options to manage your to-do list for the current session.
