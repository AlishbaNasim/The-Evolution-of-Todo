from dataclasses import dataclass
from typing import Dict, List


@dataclass
class Task:
    id: int
    description: str
    completed: bool = False


class TaskList:
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, description: str) -> Task:
        """Add a new task with the given description and return the created task"""
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        task = Task(id=self.next_id, description=description.strip())
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def get_task(self, task_id: int) -> Task:
        """Get a task by its ID, raises KeyError if not found"""
        return self.tasks[task_id]

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks sorted by ID"""
        return sorted(self.tasks.values(), key=lambda x: x.id)

    def update_task(self, task_id: int, description: str = None, completed: bool = None) -> Task:
        """Update a task's description and/or completion status"""
        if task_id not in self.tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        task = self.tasks[task_id]
        if description is not None:
            if not description or not description.strip():
                raise ValueError("Task description cannot be empty")
            task.description = description.strip()

        if completed is not None:
            task.completed = completed

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID, returns True if successful, False if not found"""
        if task_id not in self.tasks:
            return False

        del self.tasks[task_id]
        return True

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete"""
        if task_id not in self.tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        self.tasks[task_id].completed = True
        return self.tasks[task_id]

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete"""
        if task_id not in self.tasks:
            raise KeyError(f"Task with ID {task_id} not found")

        self.tasks[task_id].completed = False
        return self.tasks[task_id]