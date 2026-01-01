#!/usr/bin/env python3
"""
Test script to verify all modules can be imported without errors
"""
import sys
import os

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")

    try:
        from src.models.task import Task, TaskList
        print("PASS: Task model imported successfully")
    except ImportError as e:
        print(f"ERROR: Failed to import Task model: {e}")
        return False

    try:
        from src.services.task_service import TaskService
        print("PASS: Task service imported successfully")
    except ImportError as e:
        print(f"ERROR: Failed to import Task service: {e}")
        return False

    try:
        from src.cli.menu import ConsoleMenu
        print("PASS: Console menu imported successfully")
    except ImportError as e:
        print(f"ERROR: Failed to import Console menu: {e}")
        return False

    try:
        # Test basic functionality
        service = TaskService()
        task = service.add_task("Test import functionality")
        assert task.id == 1
        assert task.description == "Test import functionality"
        print("PASS: Basic functionality test passed")
    except Exception as e:
        print(f"ERROR: Basic functionality test failed: {e}")
        return False

    print("\nAll imports successful!")
    return True

if __name__ == "__main__":
    success = test_imports()
    if success:
        print("\nSUCCESS: All tests passed! The application modules are properly structured.")
    else:
        print("\nERROR: Some tests failed.")
        sys.exit(1)