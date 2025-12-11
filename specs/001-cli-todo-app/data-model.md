# Data Model: Phase 1: Python CLI Todo App

**Branch**: `001-cli-todo-app` | **Date**: 2025-12-11 | **Plan**: [plan.md](./plan.md)

This document outlines the data structures for the feature, based on the entities defined in the specification.

## Task Entity

Represents a single to-do item.

### Fields

| Field         | Type     | Constraints                               | Description                            |
|---------------|----------|-------------------------------------------|----------------------------------------|
| `id`          | Integer  | Required, Unique, System-Generated        | Unique identifier for the task.        |
| `title`       | String   | Required, Non-empty                       | A brief title for the task.            |
| `description` | String   | Optional                                  | A more detailed description.           |
| `status`      | String   | Required, Enum("pending", "complete")     | The current state of the task.         |

### State Transitions

The `status` field has a simple lifecycle:

- **Initial State**: `pending`
- **Allowed Transitions**:
  - `pending` -> `complete`
  - `complete` -> `pending`

### Example Object

```json
{
  "id": 1,
  "title": "Buy groceries",
  "description": "Milk, eggs, and bread.",
  "status": "pending"
}
```
