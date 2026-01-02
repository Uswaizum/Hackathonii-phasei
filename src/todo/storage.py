from typing import Dict, List, Optional
from .models import Task

class InMemoryStore:
    """Manages the in-memory storage of todo tasks."""

    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, title: str, description: str = "") -> Task:
        """Adds a new task to the store."""
        task = Task(id=self.next_id, title=title, description=description)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """Returns all tasks in the store."""
        return list(self.tasks.values())

    def delete_task(self, task_id: int) -> bool:
        """Removes a task by ID."""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def toggle_task(self, task_id: int) -> Optional[Task]:
        """Toggles the completion status of a task."""
        if task_id in self.tasks:
            task = self.tasks[task_id]
            task.is_completed = not task.is_completed
            return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
        """Updates task details."""
        if task_id in self.tasks:
            task = self.tasks[task_id]
            if title is not None:
                task.title = title
            if description is not None:
                task.description = description
            return task
        return None
