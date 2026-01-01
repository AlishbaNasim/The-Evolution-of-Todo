from typing import Optional
from src.services.task_service import TaskService
from src.models.task import Task


class ConsoleMenu:
    def __init__(self, task_service: TaskService):
        self.task_service = task_service

    def display_menu(self):
        """Display the main menu options"""
        print("\n" + "="*40)
        print("TODO LIST APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View Task List")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete")
        print("6. Mark Task Incomplete")
        print("7. Exit")
        print("="*40)

    def get_user_choice(self) -> str:
        """Get and validate user menu choice"""
        try:
            choice = input("Enter your choice (1-7): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6', '7']:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 7.")
                return None
        except KeyboardInterrupt:
            print("\nExiting application...")
            return '7'

    def add_task(self):
        """Handle adding a new task"""
        try:
            description = input("Enter task description: ").strip()
            if not description:
                print("Task description cannot be empty.")
                return

            task = self.task_service.add_task(description)
            print(f"Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def view_task_list(self):
        """Handle viewing all tasks"""
        try:
            tasks = self.task_service.get_all_tasks()
            if not tasks:
                print("Your todo list is empty.")
                return

            print("\nYour Tasks:")
            print("-" * 60)
            for task in tasks:
                status = "✓" if task.completed else "○"
                print(f"{status} [{task.id}] {task.description}")
            print("-" * 60)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def update_task(self):
        """Handle updating a task"""
        try:
            if not self._check_empty_list():
                return

            task_id = self._get_task_id("update")
            if task_id is None:
                return

            try:
                current_task = self.task_service.get_task(task_id)
                print(f"Current task: {current_task.description}")

                new_description = input(f"Enter new description (or press Enter to keep '{current_task.description}'): ").strip()

                if new_description == "":
                    new_description = None
                elif not new_description:
                    print("Task description cannot be empty.")
                    return

                self.task_service.update_task(task_id, description=new_description)
                print("Task updated successfully.")
            except KeyError:
                print(f"Task with ID {task_id} not found.")
            except ValueError as e:
                print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def delete_task(self):
        """Handle deleting a task"""
        try:
            if not self._check_empty_list():
                return

            task_id = self._get_task_id("delete")
            if task_id is None:
                return

            try:
                success = self.task_service.delete_task(task_id)
                if success:
                    print("Task deleted successfully.")
                else:
                    print(f"Task with ID {task_id} not found.")
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_task_complete(self):
        """Handle marking a task as complete"""
        try:
            if not self._check_empty_list():
                return

            task_id = self._get_task_id("mark complete")
            if task_id is None:
                return

            try:
                self.task_service.mark_complete(task_id)
                print("Task marked as complete.")
            except KeyError:
                print(f"Task with ID {task_id} not found.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def mark_task_incomplete(self):
        """Handle marking a task as incomplete"""
        try:
            if not self._check_empty_list():
                return

            task_id = self._get_task_id("mark incomplete")
            if task_id is None:
                return

            try:
                self.task_service.mark_incomplete(task_id)
                print("Task marked as incomplete.")
            except KeyError:
                print(f"Task with ID {task_id} not found.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

    def _check_empty_list(self) -> bool:
        """Check if task list is empty and notify user"""
        tasks = self.task_service.get_all_tasks()
        if not tasks:
            print("Your todo list is empty. Add some tasks first.")
            return False
        return True

    def _get_task_id(self, operation: str) -> Optional[int]:
        """Get and validate task ID from user input"""
        try:
            task_id_input = input(f"Enter task ID to {operation}: ").strip()
            if not task_id_input:
                print("Task ID cannot be empty.")
                return None

            try:
                task_id = int(task_id_input)
                if task_id <= 0:
                    print("Task ID must be a positive integer.")
                    return None
                return task_id
            except ValueError:
                print("Invalid task ID. Please enter a number.")
                return None
        except KeyboardInterrupt:
            print("\nOperation cancelled.")
            return None