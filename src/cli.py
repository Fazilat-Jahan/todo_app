import src.services as services

def display_menu():
    """Displays the main menu."""
    print("\n--- To-Do List Menu ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Update Task")
    print("4. Toggle Task Status")
    print("5. Delete Task")
    print("6. Exit")

def add_task_flow():
    """Handles the user flow for adding a new task."""
    title = input("Enter task title: ").strip()
    if not title:
        print("\nTask title cannot be empty. Task not added.")
        return
    description = input("Enter task description: ").strip()
    task = services.add_task(title, description)
    print(f"\nTask '{task.title}' added successfully with ID {task.id}.")

def list_tasks_flow():
    """Handles the user flow for listing all tasks."""
    tasks = services.get_all_tasks()
    if not tasks:
        print("\nNo tasks found.")
    else:
        print("\n--- Your To-Do List ---")
        for task in tasks:
            status_symbol = "✓" if task.status == "complete" else "✗"
            print(f"[{status_symbol}] ID: {task.id} | Title: {task.title} | Description: {task.description}")
        print("-----------------------")

def update_task_flow():
    """Handles the user flow for updating a task."""
    try:
        task_id = int(input("Enter the ID of the task to update: "))
        title = input("Enter the new title: ").strip()
        if not title:
            print("\nTask title cannot be empty. Task not updated.")
            return
        description = input("Enter the new description: ").strip()
        updated_task = services.update_task(task_id, title, description)
        if updated_task:
            print(f"\nTask {task_id} updated successfully.")
        else:
            print(f"\nTask with ID {task_id} not found.")
    except ValueError:
        print("\nInvalid input. Please enter a valid number for the task ID.")

def toggle_task_status_flow():
    """Handles the user flow for toggling a task's status."""
    try:
        task_id = int(input("Enter the ID of the task to toggle: "))
        task = services.toggle_task_status(task_id)
        if task:
            print(f"\nTask {task_id} status changed to '{task.status}'.")
        else:
            print(f"\nTask with ID {task_id} not found.")
    except ValueError:
        print("\nInvalid input. Please enter a valid number for the task ID.")

def delete_task_flow():
    """Handles the user flow for deleting a task."""
    try:
        task_id = int(input("Enter the ID of the task to delete: "))
        if services.delete_task(task_id):
            print(f"\nTask with ID {task_id} deleted successfully.")
        else:
            print(f"\nTask with ID {task_id} not found.")
    except ValueError:
        print("\nInvalid input. Please enter a valid number for the task ID.")
