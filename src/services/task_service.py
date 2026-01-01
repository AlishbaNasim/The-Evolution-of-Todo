from typing import List
from src.models.task import Task, TaskList


class TaskService:
    def __init__(self):
        self.task_list = TaskList()

    def add_task(self, description: str) -> Task:
        """Add a new task with the given description"""
        return self.task_list.add_task(description)

    def get_task(self, task_id: int) -> Task:
        """Get a task by its ID"""
        return self.task_list.get_task(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return self.task_list.get_all_tasks()

    def update_task(self, task_id: int, description: str = None, completed: bool = None) -> Task:
        """Update a task's description and/or completion status"""
        return self.task_list.update_task(task_id, description, completed)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        return self.task_list.delete_task(task_id)

    def mark_complete(self, task_id: int) -> Task:
        """Mark a task as complete"""
        return self.task_list.mark_complete(task_id)

    def mark_incomplete(self, task_id: int) -> Task:
        """Mark a task as incomplete"""
        return self.task_list.mark_incomplete(task_id)

    def get_next_id(self) -> int:
        """Get the next available task ID"""
        return self.task_list.next_id