from typing import Dict, List
from src.task import Task

class InMemoryStorage:
    """
    Manages the in-memory storage of tasks.
    """
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1

    def add_task(self, task: Task) -> Task:
        """Adds a task to the storage."""
        task.id = self._next_id
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Task | None:
        """Retrieves a task by its ID."""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Returns a list of all tasks."""
        return list(self._tasks.values())

    def update_task(self, task_id: int, title: str, description: str) -> Task | None:
        """Updates a task's title and description."""
        if task_id in self._tasks:
            self._tasks[task_id].title = title
            self._tasks[task_id].description = description
            return self._tasks[task_id]
        return None

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by its ID."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def toggle_task_status(self, task_id: int) -> Task | None:
        """Toggles the status of a task."""
        if task_id in self._tasks:
            task = self._tasks[task_id]
            if task.status == "pending":
                task.status = "complete"
            else:
                task.status = "pending"
            return task
        return None
