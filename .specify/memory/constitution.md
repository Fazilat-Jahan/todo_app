<!--
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0
- Modified principles:
  - [PRINCIPLE_1_NAME] -> Phase I Scope: MVP First
  - [PRINCIPLE_2_NAME] -> User-Centric CLI
  - [PRINCIPLE_3_NAME] -> Modern Python Stack
  - [PRINCIPLE_4_NAME] -> Well-Defined Data Model
  - [PRINCIPLE_5_NAME] -> Testability
  - [PRINCIPLE_6_NAME] -> Spec-Driven Development
- Added sections: None
- Removed sections: None
- Templates requiring updates: None
- Follow-up TODOs: None
-->
# Todo App Constitution

## Core Principles

### I. Phase I Scope: MVP First
For Phase I, the project is strictly limited to a Python CLI application with in-memory data storage (e.g., list/dictionary). There will be no database or file-based persistence. Core features are limited to: Add Task, Delete Task, Update Task, List Tasks, and Mark Task Complete/Toggle.

### II. User-Centric CLI
The command-line interface must be menu-driven to guide the user. Robust input validation is mandatory for all user inputs to prevent errors and provide a clear, stable experience.

### III. Modern Python Stack
The project must use the latest stable version of Python. All dependencies must be managed within a virtual environment (`venv`). The `uv` tool should be used for running scripts and managing tasks.

### IV. Well-Defined Data Model
Every task within the application must adhere to a strict, consistent data structure:
- `id`: A unique identifier.
- `title`: A brief, descriptive title.
- `description`: A more detailed description of the task.
- `status`: The current state of the task, restricted to "pending" or "complete".

### V. Testability
All business logic must be written in a way that is easily testable. Unit tests should be created to validate the behavior of core functions, independent of the CLI.

### VI. Spec-Driven Development
All development work must adhere to the Spec-Driven Development (SDD) methodology. This includes creating specifications, architectural plans, and task lists using the project's templates before implementation begins.

## Development Workflow

The development process will follow the Red-Green-Refactor cycle where applicable, especially for business logic. All changes must be tied to a task defined in a `tasks.md` file, which is derived from a `plan.md` and `spec.md`.

## Governance

This Constitution is the authoritative source for project rules and principles. Any proposed amendments must be documented, reviewed, and approved by the project owner. All pull requests and code reviews must verify compliance with these principles.

**Version**: 1.0.0 | **Ratified**: 2025-12-10 | **Last Amended**: 2025-12-10