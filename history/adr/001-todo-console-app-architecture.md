# ADR 001: Todo Console Application Architecture

## Status
Accepted

## Context
We need to implement a Phase I todo list console application that operates entirely in memory with no persistence beyond the application session. The application must provide basic functionality for adding, viewing, updating, deleting, and marking tasks as complete/incomplete.

## Decision
We will implement a layered architecture with three main components:

1. **Models Layer** (`src/models/task.py`):
   - Task dataclass with id, description, and completed fields
   - TaskList class to manage the in-memory collection using a dictionary with ID as key
   - Sequential ID generation starting from 1

2. **Services Layer** (`src/services/task_service.py`):
   - TaskService class to encapsulate business logic
   - Methods for all CRUD operations and status changes
   - Acts as an abstraction between data models and UI

3. **CLI Layer** (`src/cli/menu.py`):
   - ConsoleMenu class to handle user interface
   - Menu-driven interface with 7 options
   - Input validation and error handling

## Alternatives Considered

### Alternative 1: Monolithic Approach
- Single file with all functionality
- Simpler for a small application
- Rejected due to lack of separation of concerns and maintainability

### Alternative 2: Database Storage
- Use SQLite or file-based storage
- Would provide persistence
- Rejected as it violates the in-memory-only requirement for Phase I

### Alternative 3: Different Data Structures
- Use a list instead of dictionary for task storage
- Simpler but less efficient for ID-based operations
- Rejected as dictionary provides O(1) lookup time which is more efficient

## Consequences

### Positive
- Clear separation of concerns making the code more maintainable
- Efficient O(1) lookup by ID for task operations
- Easy to test individual components
- Follows clean architecture principles
- Meets the in-memory requirement without external dependencies

### Negative
- More complex initial setup than monolithic approach
- Slightly more files to manage
- Data is lost when application exits (though this was a requirement)

## Rationale
This architecture balances simplicity with good software engineering practices. It meets all the requirements for Phase I while maintaining a clean, testable structure that could be extended in future phases. The in-memory approach with dictionary storage provides efficient access patterns while keeping the implementation straightforward.