# Interface Contract: Todo List Console Application

**Feature**: Todo List Console Application
**Date**: 2025-12-31
**Related Spec**: [specs/1-todo-phase1-console/spec.md](specs/1-todo-phase1-console/spec.md)

## Overview

This document defines the interface contracts for the in-memory Python console todo list application, specifying the expected user interactions, error handling, and behavioral contracts.

## Application Entry Point

**Command**: `python src/main.py`

**Expected Behavior**:
- Displays welcome message
- Shows application is in-memory only
- Presents main menu continuously until exit
- Handles keyboard interrupts gracefully

## Console Menu Interface

### Main Menu Display

**Prompt**: Shows numbered options 1-7 with descriptions:
1. Add Task
2. View Task List
3. Update Task
4. Delete Task
5. Mark Task Complete
6. Mark Task Incomplete
7. Exit

**Format**:
```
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
Enter your choice (1-7):
```

### User Input Processing

**Input**: Single character (1-7) followed by Enter

**Validation**:
- Accepts only characters '1' through '7'
- Shows error message for invalid input
- Prompts again after error

**Error Response**:
```
Invalid choice. Please enter a number between 1 and 7.
```

## Feature Contracts

### 1. Add Task (Option 1)

**Prompt**:
```
Enter task description:
```

**Input Validation**:
- Minimum length: 1 character after stripping whitespace
- Maximum length: 500 characters
- Cannot be empty or whitespace-only

**Success Response**:
```
Task added successfully with ID: {new_task_id}
```

**Error Responses**:
- Empty description: "Task description cannot be empty."

### 2. View Task List (Option 2)

**Success Response** (when tasks exist):
```
Your Tasks:
------------------------------------------------------------
{status_symbol} [ID] {description}
{status_symbol} [ID] {description}
...
------------------------------------------------------------
```
- `{status_symbol}`: ✓ for completed, ○ for pending
- `{ID}`: Numeric task identifier
- `{description}`: Task description text

**Success Response** (when no tasks):
```
Your todo list is empty.
```

### 3. Update Task (Option 3)

**Pre-check**: Validates task list is not empty, shows "Your todo list is empty. Add some tasks first." if empty

**Prompt for Task ID**:
```
Enter task ID to update:
```

**ID Validation**:
- Must be a positive integer
- Must exist in current task list
- Shows error for invalid or non-existent IDs

**Success Flow**:
```
Current task: {current_description}
Enter new description (or press Enter to keep '{current_description}'):
```

**Success Response**:
```
Task updated successfully.
```

**Error Responses**:
- Invalid ID format: "Invalid task ID. Please enter a number."
- Non-existent ID: "Task with ID {id} not found."
- Empty new description: "Task description cannot be empty."

### 4. Delete Task (Option 4)

**Pre-check**: Validates task list is not empty

**Prompt for Task ID**:
```
Enter task ID to delete:
```

**Success Response**:
```
Task deleted successfully.
```

**Error Responses**:
- Invalid ID format: "Invalid task ID. Please enter a number."
- Non-existent ID: "Task with ID {id} not found."

### 5. Mark Task Complete (Option 5)

**Pre-check**: Validates task list is not empty

**Prompt for Task ID**:
```
Enter task ID to mark complete:
```

**Success Response**:
```
Task marked as complete.
```

**Error Responses**:
- Invalid ID format: "Invalid task ID. Please enter a number."
- Non-existent ID: "Task with ID {id} not found."

### 6. Mark Task Incomplete (Option 6)

**Pre-check**: Validates task list is not empty

**Prompt for Task ID**:
```
Enter task ID to mark incomplete:
```

**Success Response**:
```
Task marked as incomplete.
```

**Error Responses**:
- Invalid ID format: "Invalid task ID. Please enter a number."
- Non-existent ID: "Task with ID {id} not found."

### 7. Exit (Option 7)

**Behavior**:
```
Thank you for using the Todo List Application!
```
- Terminates the application gracefully

## Error Handling Contracts

### Invalid Task ID Handling
**Trigger**: User enters non-existent task ID
**Response**: "Task with ID {id} not found."

### Empty List Handling
**Trigger**: User attempts operation requiring tasks on empty list
**Response**: "Your todo list is empty. Add some tasks first."

### Invalid Input Handling
**Trigger**: User enters non-numeric input where number expected
**Response**: "Invalid task ID. Please enter a number."

### Empty Description Handling
**Trigger**: User enters empty or whitespace-only description
**Response**: "Task description cannot be empty."

## Data Persistence Contract

### In-Memory Only
- All data exists only in memory during application session
- No data persists beyond application termination
- All tasks are lost when application exits
- Application warns users about in-memory nature on startup

## ID Management Contract

### Sequential Assignment
- New tasks receive incrementing IDs starting from 1
- IDs are never reused after deletion
- ID sequence continues from highest used ID + 1
- IDs are positive integers only

## Pause Behavior Contract

### Post-Operation Pause
- Application pauses after each operation with:
```
Press Enter to continue...
```
- Allows user to see operation result
- Returns to main menu after Enter key press

## Interrupt Handling Contract

### Keyboard Interrupt (Ctrl+C)
- During menu selection: Displays "Exiting application..." and terminates
- During input: Displays "Operation cancelled." and returns to menu

## Validation Rules

### Task Description
- Required: Must have content after stripping whitespace
- Minimum: 1 character after stripping
- Maximum: 500 characters
- Cannot be empty string or whitespace-only

### Task ID
- Required: Must be provided for ID-dependent operations
- Type: Positive integer only
- Range: 1 to current highest ID in list
- Existence: Must correspond to existing task

## Success Indicators

### Visual Indicators
- Pending tasks: ○ symbol
- Completed tasks: ✓ symbol
- Clear ID numbering: [ID] format
- Consistent formatting across all displays

## Error Recovery Contract

### Graceful Continuation
- Application continues running after errors
- Error messages are clear and actionable
- User returns to main menu after error
- No data corruption from invalid inputs