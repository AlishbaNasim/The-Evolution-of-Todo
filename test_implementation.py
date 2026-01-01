#!/usr/bin/env python3
"""
Test script to validate the Todo List Console Application implementation
"""
import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.services.task_service import TaskService
from src.cli.menu import ConsoleMenu
from src.models.task import Task, TaskList


def test_task_model():
    """Test the Task model and TaskList functionality"""
    print("Testing Task Model and TaskList...")

    # Create a TaskList
    task_list = TaskList()

    # Test adding a task
    task1 = task_list.add_task("Test task 1")
    assert task1.id == 1
    assert task1.description == "Test task 1"
    assert task1.completed == False

    # Test adding another task
    task2 = task_list.add_task("Test task 2")
    assert task2.id == 2
    assert task2.description == "Test task 2"

    # Test getting all tasks
    all_tasks = task_list.get_all_tasks()
    assert len(all_tasks) == 2
    assert all_tasks[0].id == 1
    assert all_tasks[1].id == 2

    # Test updating a task
    updated_task = task_list.update_task(1, description="Updated task 1", completed=True)
    assert updated_task.description == "Updated task 1"
    assert updated_task.completed == True

    # Test marking complete/incomplete
    task_list.mark_complete(2)
    assert task_list.get_task(2).completed == True

    task_list.mark_incomplete(2)
    assert task_list.get_task(2).completed == False

    # Test deleting a task
    result = task_list.delete_task(1)
    assert result == True
    assert 1 not in task_list.tasks

    print("PASS: Task Model tests passed")


def test_task_service():
    """Test the TaskService functionality"""
    print("Testing Task Service...")

    service = TaskService()

    # Test adding a task
    task = service.add_task("Service test task")
    assert task.id == 1
    assert task.description == "Service test task"

    # Test getting all tasks
    tasks = service.get_all_tasks()
    assert len(tasks) == 1

    # Test updating a task
    updated_task = service.update_task(1, description="Updated service task", completed=True)
    assert updated_task.description == "Updated service task"
    assert updated_task.completed == True

    print("PASS: Task Service tests passed")


def test_error_handling():
    """Test error handling in the models"""
    print("Testing Error Handling...")

    task_list = TaskList()

    # Test adding empty task (should raise ValueError)
    try:
        task_list.add_task("")
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected

    try:
        task_list.add_task("   ")  # Only whitespace
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected

    # Test updating with empty description (should raise ValueError)
    task = task_list.add_task("Valid task")
    try:
        task_list.update_task(task.id, description="")
        assert False, "Should have raised ValueError"
    except ValueError:
        pass  # Expected

    # Test accessing non-existent task (should raise KeyError)
    try:
        task_list.get_task(999)
        assert False, "Should have raised KeyError"
    except KeyError:
        pass  # Expected

    print("PASS: Error Handling tests passed")


def main():
    """Run all tests"""
    print("Running tests for Todo List Console Application...")

    test_task_model()
    test_task_service()
    test_error_handling()

    print("\nSUCCESS: All tests passed! The implementation is working correctly.")


if __name__ == "__main__":
    main()