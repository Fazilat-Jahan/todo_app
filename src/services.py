from src.task import Task
from src.storage import InMemoryStorage

storage = InMemoryStorage()

def add_task(title: str, description: str) -> Task:
    """
    Creates a new task and adds it to storage.
    """
    task = Task(id=0, title=title, description=description)
    return storage.add_task(task)

def get_all_tasks() -> list[Task]:
    """
    Retrieves all tasks from storage.
    """
    return storage.get_all_tasks()

def update_task(task_id: int, title: str, description: str) -> Task | None:
    """
    Updates a task's title and description.
    """
    return storage.update_task(task_id, title, description)

def toggle_task_status(task_id: int) -> Task | None:
    """
    Toggles a task's status.
    """
    return storage.toggle_task_status(task_id)

def delete_task(task_id: int) -> bool:
    """
    Deletes a task from storage.
    """
    return storage.delete_task(task_id)
