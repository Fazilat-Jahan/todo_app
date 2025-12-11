# Tasks: Phase 1: Python CLI Todo App

**Input**: Design documents from `specs/001-cli-todo-app/`
**Prerequisites**: plan.md, spec.md

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure.

- [x] T001 Create project directories: `src/` and `tests/unit/`.
- [x] T002 Create empty `__init__.py` files in `src/`, `tests/`, and `tests/unit/`.
- [x] T003 Create an empty `requirements.txt` at the repository root.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core data structures and storage mechanisms that all features will depend on.

- [x] T004 Implement the `Task` data class in `src/task.py` as defined in `data-model.md`.
- [x] T005 Implement the in-memory storage module in `src/storage.py` to manage a dictionary of tasks and a task ID counter.

**Checkpoint**: Foundation ready - user story implementation can now begin.

---

## Phase 3: User Story 1 - Add a new task (Priority: P1) 🎯 MVP

**Goal**: Allow a user to add a new task to the in-memory list.
**Independent Test**: A user can start the app, select "Add Task", provide a title and description, and the task is successfully stored.

### Implementation for User Story 1

- [x] T006 [US1] Implement the `add_task` function in `src/services.py`, which takes a title and description, creates a `Task` object, and saves it to storage.
- [x] T007 [US1] Implement the initial CLI menu loop in `src/main.py` and a function in `src/cli.py` to handle the "Add Task" user flow.
- [x] T008 [US1] Write a unit test in `tests/unit/test_services.py` to verify that `add_task` correctly adds a task to storage.

**Checkpoint**: User Story 1 should be functional and testable.

---

## Phase 4: User Story 2 - List all tasks (Priority: P1)

**Goal**: Allow a user to see all the tasks they have created.
**Independent Test**: After adding tasks, a user can select "List Tasks" and see them displayed correctly.

### Implementation for User Story 2

- [x] T009 [US2] Implement the `get_all_tasks` function in `src/services.py`.
- [x] T010 [US2] Implement the "List Tasks" flow in `src/cli.py` to display all tasks returned by the service.
- [x] T011 [US2] Write a unit test in `tests/unit/test_services.py` for `get_all_tasks`.

**Checkpoint**: User Stories 1 and 2 should be functional.

---

## Phase 5: User Story 3 - Update an existing task (Priority: P2)

**Goal**: Allow a user to modify the title or description of a task.
**Independent Test**: A user can update a task by its ID and see the changes when they list the tasks.

### Implementation for User Story 3

- [x] T012 [US3] Implement the `update_task` function in `src/services.py`.
- [x] T013 [US3] Implement the "Update Task" flow in `src/cli.py`.
- [x] T014 [US3] Write a unit test in `tests/unit/test_services.py` for `update_task`.

---

## Phase 6: User Story 4 - Mark a task complete/pending (Priority: P2)

**Goal**: Allow a user to toggle the status of a task.
**Independent Test**: A user can change a task's status and see the new status reflected in the task list.

### Implementation for User Story 4

- [x] T015 [US4] Implement the `toggle_task_status` function in `src/services.py`.
- [x] T016 [US4] Implement the "Toggle Task Status" flow in `src/cli.py`.
- [x] T017 [US4] Write a unit test in `tests/unit/test_services.py` for `toggle_task_status`.

---

## Phase 7: User Story 5 - Delete a task (Priority: P2)

**Goal**: Allow a user to remove a task from their list.
**Independent Test**: A user can delete a task by ID, and it will no longer appear in the task list.

### Implementation for User Story 5

- [x] T018 [US5] Implement the `delete_task` function in `src/services.py`.
- [x] T019 [US5] Implement the "Delete Task" flow in `src/cli.py`.
- [x] T020 [US5] Write a unit test in `tests/unit/test_services.py` for `delete_task`.

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Final improvements affecting the overall user experience.

- [x] T021 Implement robust input validation and user-friendly error messages in `src/cli.py` for all operations (e.g., handling non-existent IDs, invalid menu choices).
- [x] T022 Refine the main loop in `src/main.py` to ensure a smooth exit and clear screen between actions.
- [x] T023 Review the complete codebase for style, clarity, and adherence to the project constitution.

---

## Dependencies & Execution Order

- **Phase 1 (Setup)** & **Phase 2 (Foundational)** must be completed before any user story work begins.
- User story phases can be completed in priority order (US1, US2, US3, US4, US5).
- **Phase 8 (Polish)** should be done last.
- Within each user story, the order should be: service logic -> CLI integration -> unit test.
- No significant parallel opportunities exist as most tasks modify the same core files (`cli.py`, `services.py`).

## Implementation Strategy

The project will follow an MVP-first, incremental delivery approach.
1. Complete Setup and Foundational phases.
2. Implement and test User Story 1 & 2 to achieve a basic but valuable MVP (add and see tasks).
3. Incrementally add the remaining user stories (Update, Toggle, Delete).
4. Complete the Polish phase to finalize the user experience.
