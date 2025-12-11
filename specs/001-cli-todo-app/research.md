# Research & Decisions: Phase 1: Python CLI Todo App

**Branch**: `001-cli-todo-app` | **Date**: 2025-12-11 | **Plan**: [plan.md](./plan.md)

## Phase 0: Outline & Research

No "NEEDS CLARIFICATION" markers were identified in the technical context, as the project requirements are straightforward and map to a standard, simple technology stack.

### Technology Choices

- **Decision**: The project will be built using only the Python 3.12 standard library. `pytest` will be used for testing.
- **Rationale**: The feature specification calls for a simple, in-memory CLI application. The standard library provides all necessary functionality for this task, including data structures (dictionaries) and user input handling. Introducing external dependencies would add unnecessary complexity. `pytest` is the de-facto standard for testing in the Python ecosystem.
- **Alternatives Considered**:
  - **Click/Typer**: Considered for building the CLI, but a simple menu-driven loop using `input()` is sufficient for the MVP and avoids an external dependency.
  - **SQLite**: Considered for storage, but explicitly ruled out by the "in-memory only" requirement in the specification.
