import pytest
from src.services import add_task, storage
from src.task import Task
import src.services as services

@pytest.fixture(autouse=True)
def clear_storage_before_each_test():
    """Fixture to clear storage before each test."""
    storage._tasks.clear()
    storage._next_id = 1

def test_add_task():
    """
    Tests that add_task correctly adds a task to storage.
    """
    title = "Test Task"
    description = "Test Description"
    
    # Action
    created_task = add_task(title, description)
    
    # Assertions
    assert created_task.id == 1
    assert created_task.title == title
    assert created_task.description == description
    assert created_task.status == "pending"
    
    retrieved_task = storage.get_task(1)
    assert retrieved_task is not None
    assert retrieved_task == created_task
    
    all_tasks = storage.get_all_tasks()
    assert len(all_tasks) == 1
    assert all_tasks[0] == created_task

def test_get_all_tasks():
    """
    Tests that get_all_tasks returns all tasks from storage.
    """
    # Setup
    add_task("Task 1", "Desc 1")
    add_task("Task 2", "Desc 2")
    
    # Action
    all_tasks = storage.get_all_tasks()
    
    # Assertions
    assert len(all_tasks) == 2
    assert all_tasks[0].title == "Task 1"
    assert all_tasks[1].title == "Task 2"

def test_update_task():
    """
    Tests that update_task correctly updates a task in storage.
    """
    # Setup
    original_task = add_task("Original Title", "Original Desc")
    
    # Action
    updated_task = storage.update_task(original_task.id, "New Title", "New Desc")
    
    # Assertions
    assert updated_task is not None
    assert updated_task.id == original_task.id
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Desc"
    
    retrieved_task = storage.get_task(original_task.id)
    assert retrieved_task is not None
    assert retrieved_task.title == "New Title"

def test_toggle_task_status():
    """
    Tests that toggle_task_status correctly changes a task's status.
    """
    # Setup
    task = add_task("Toggle Me", "Description")
    assert task.status == "pending"

    # Action 1: Toggle to complete
    toggled_task = services.toggle_task_status(task.id)
    
    # Assertions 1
    assert toggled_task is not None
    assert toggled_task.status == "complete"
    assert services.storage.get_task(task.id).status == "complete"

    # Action 2: Toggle back to pending
    toggled_task = services.toggle_task_status(task.id)

    # Assertions 2
    assert toggled_task is not None
    assert toggled_task.status == "pending"
    assert services.storage.get_task(task.id).status == "pending"

def test_delete_task():
    """
    Tests that delete_task correctly removes a task from storage.
    """
    # Setup
    task_to_delete = add_task("Delete Me", "Description")
    task_to_keep = add_task("Keep Me", "Description")
    
    # Action
    deleted = services.delete_task(task_to_delete.id)
    
    # Assertions
    assert deleted is True
    assert services.storage.get_task(task_to_delete.id) is None
    assert services.storage.get_task(task_to_keep.id) is not None
    assert len(services.storage.get_all_tasks()) == 1
    
    # Test deleting non-existent task
    deleted_non_existent = services.delete_task(999)
    assert deleted_non_existent is False
