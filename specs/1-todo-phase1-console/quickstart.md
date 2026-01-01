# Quickstart: Todo List Console Application

**Feature**: Todo List Console Application
**Date**: 2025-12-31
**Related Spec**: [specs/1-todo-phase1-console/spec.md](specs/1-todo-phase1-console/spec.md)

## Overview

This quickstart guide provides instructions to quickly set up and run the in-memory Python console todo list application for development and testing purposes.

## Prerequisites

- Python 3.11 or higher
- pip package manager (for testing dependencies)
- Git (for version control)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Set Up Virtual Environment (Optional but recommended)

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Project Structure

Create the following directory structure:

```
src/
├── main.py
├── models/
│   └── task.py
├── services/
│   └── task_service.py
└── cli/
    └── menu.py
tests/
├── test_task_model.py
├── test_task_service.py
└── test_console_flow.py
```

## Implementation Steps

### 1. Create the Task Model

Create `src/models/task.py`:

```python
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
```

### 2. Create the Task Service

Create `src/services/task_service.py`:

```python
from typing import List
from ..models.task import Task, TaskList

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
```

### 3. Create the Console Menu Interface

Create `src/cli/menu.py`:

```python
from typing import Optional
from ..services.task_service import TaskService
from ..models.task import Task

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
```

### 4. Create Main Application

Create `src/main.py`:

```python
from .services.task_service import TaskService
from .cli.menu import ConsoleMenu

def main():
    """Main application entry point"""
    print("Welcome to the Todo List Application!")
    print("This is an in-memory console application.")
    print("All data will be lost when the application exits.")

    task_service = TaskService()
    menu = ConsoleMenu(task_service)

    while True:
        menu.display_menu()
        choice = menu.get_user_choice()

        if choice == '1':
            menu.add_task()
        elif choice == '2':
            menu.view_task_list()
        elif choice == '3':
            menu.update_task()
        elif choice == '4':
            menu.delete_task()
        elif choice == '5':
            menu.mark_task_complete()
        elif choice == '6':
            menu.mark_task_incomplete()
        elif choice == '7':
            print("Thank you for using the Todo List Application!")
            break

        # Pause to let user see the result before showing menu again
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
```

## Running the Application

### 1. Start the Console Application

```bash
cd src
python main.py
```

### 2. Using the Application

The application will present a menu with options:
- **Add Task**: Enter a description for a new task
- **View Task List**: See all tasks with their completion status
- **Update Task**: Change the description of an existing task
- **Delete Task**: Remove a task by its ID
- **Mark Task Complete**: Mark a task as completed
- **Mark Task Incomplete**: Mark a completed task as pending
- **Exit**: Close the application

## Running Tests

### Unit Tests

```bash
# Install testing dependencies
pip install pytest

# Run all tests
python -m pytest tests/

# Run specific test files
python -m pytest tests/test_task_model.py
python -m pytest tests/test_task_service.py
python -m pytest tests/test_console_flow.py
```

## Example Usage

```
Welcome to the Todo List Application!
This is an in-memory console application.
All data will be lost when the application exits.

========================================
TODO LIST APPLICATION
========================================
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
========================================
Enter your choice (1-7): 1
Enter task description: Buy groceries
Task added successfully with ID: 1

Press Enter to continue...

========================================
TODO LIST APPLICATION
========================================
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
========================================
Enter your choice (1-7): 1
Enter task description: Finish report
Task added successfully with ID: 2

Press Enter to continue...

========================================
TODO LIST APPLICATION
========================================
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit
========================================
Enter your choice (1-7): 2

Your Tasks:
------------------------------------------------------------
○ [1] Buy groceries
○ [2] Finish report
------------------------------------------------------------

Press Enter to continue...
```

## Error Handling

The application handles various error cases:
- Invalid menu choices
- Non-existent task IDs
- Empty task descriptions
- Empty task lists
- Invalid numeric inputs

## Configuration Options

### No Configuration Required

This application has no external configuration files. All behavior is defined in the code.

## Troubleshooting

### Common Issues

1. **Import Errors**:
   - Ensure you're running from the correct directory
   - Verify all files are in the correct locations

2. **Invalid Task ID Errors**:
   - Verify the task ID exists in the current session
   - Remember that IDs are only valid during the current run

3. **Empty List Operations**:
   - The application prevents operations on empty lists where appropriate
   - Add tasks before trying to update or delete them

### Memory Considerations

- All data is stored in memory only
- Data is lost when the application exits
- Suitable for small lists (up to thousands of tasks)

## Next Steps

1. Implement additional features as needed
2. Add more sophisticated error handling
3. Enhance the user interface
4. Add testing coverage
5. Consider persistence options for future phases