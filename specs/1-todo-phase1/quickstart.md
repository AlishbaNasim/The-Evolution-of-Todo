# Quickstart: Todo List Core Functionality

**Feature**: Todo List Core Functionality
**Date**: 2025-12-31
**Related Spec**: [specs/1-todo-phase1/spec.md](specs/1-todo-phase1/spec.md)

## Overview

This quickstart guide provides instructions to quickly set up and run the todo list application for development and testing purposes.

## Prerequisites

- Python 3.11 or higher
- pip package manager
- Git (for version control)
- A Neon DB account and connection string (or local PostgreSQL)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Set Up Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install fastapi uvicorn sqlmodel python-dotenv pytest httpx
```

### 4. Environment Configuration

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/todo_db
NEON_DB_URL=your_neon_connection_string_here
ENVIRONMENT=development
```

### 5. Project Structure

Create the following directory structure:

```
backend/
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── todo_model.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_service.py
│   └── api/
│       ├── __init__.py
│       └── todo_router.py
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   └── test_todo_model.py
│   ├── integration/
│   │   ├── __init__.py
│   │   └── test_todo_api.py
│   └── contract/
│       ├── __init__.py
│       └── test_todo_contracts.py
├── requirements.txt
└── .env
```

## Implementation Steps

### 1. Create the Todo Model

Create `backend/src/models/todo_model.py`:

```python
from sqlmodel import SQLModel, Field
from datetime import datetime
from typing import Optional

class TodoItemBase(SQLModel):
    description: str = Field(min_length=1, max_length=500)
    completed: bool = Field(default=False)

class TodoItem(TodoItemBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

class TodoItemRead(TodoItemBase):
    id: int
    created_at: datetime
    updated_at: datetime

class TodoItemUpdate(SQLModel):
    description: Optional[str] = Field(default=None, min_length=1, max_length=500)
    completed: Optional[bool] = None
```

### 2. Create the Todo Service

Create `backend/src/services/todo_service.py`:

```python
from sqlmodel import Session, select
from typing import List, Optional
from ..models.todo_model import TodoItem, TodoItemUpdate

class TodoService:
    @staticmethod
    def create_todo(session: Session, todo: TodoItem) -> TodoItem:
        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo

    @staticmethod
    def get_todo_by_id(session: Session, todo_id: int) -> Optional[TodoItem]:
        return session.get(TodoItem, todo_id)

    @staticmethod
    def get_all_todos(session: Session) -> List[TodoItem]:
        return session.exec(select(TodoItem)).all()

    @staticmethod
    def update_todo(session: Session, todo_id: int, todo_update: TodoItemUpdate) -> Optional[TodoItem]:
        todo = session.get(TodoItem, todo_id)
        if not todo:
            return None

        update_data = todo_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(todo, field, value)

        session.add(todo)
        session.commit()
        session.refresh(todo)
        return todo

    @staticmethod
    def delete_todo(session: Session, todo_id: int) -> bool:
        todo = session.get(TodoItem, todo_id)
        if not todo:
            return False

        session.delete(todo)
        session.commit()
        return True
```

### 3. Create the Todo API Router

Create `backend/src/api/todo_router.py`:

```python
from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import Session
from typing import List
from ..models.todo_model import TodoItem, TodoItemRead, TodoItemUpdate
from ..services.todo_service import TodoService
from ..database import get_session

router = APIRouter(prefix="/todos", tags=["todos"])

@router.post("/", response_model=TodoItemRead)
def create_todo(todo: TodoItem, session: Session = Depends(get_session)):
    if not todo.description or not todo.description.strip():
        raise HTTPException(status_code=400, detail="Description cannot be empty")
    return TodoService.create_todo(session, todo)

@router.get("/", response_model=List[TodoItemRead])
def read_todos(session: Session = Depends(get_session)):
    return TodoService.get_all_todos(session)

@router.get("/{todo_id}", response_model=TodoItemRead)
def read_todo(todo_id: int, session: Session = Depends(get_session)):
    todo = TodoService.get_todo_by_id(session, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@router.put("/{todo_id}", response_model=TodoItemRead)
def update_todo(todo_id: int, todo_update: TodoItemUpdate, session: Session = Depends(get_session)):
    todo = TodoService.update_todo(session, todo_id, todo_update)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@router.delete("/{todo_id}")
def delete_todo(todo_id: int, session: Session = Depends(get_session)):
    success = TodoService.delete_todo(session, todo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}
```

### 4. Create Database Configuration

Create `backend/src/database.py`:

```python
from sqlmodel import create_engine, Session
from .models.todo_model import TodoItem
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo.db")

engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
```

### 5. Create Main Application

Create `backend/src/main.py`:

```python
from fastapi import FastAPI
from .api.todo_router import router as todo_router
from .database import create_db_and_tables
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(todo_router)

@app.get("/")
def read_root():
    return {"message": "Todo List API", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
```

## Running the Application

### 1. Start the Development Server

```bash
cd backend
python -m uvicorn src.main:app --reload --port 8000
```

### 2. Access the API

The API will be available at:
- Documentation: http://localhost:8000/docs
- Redoc: http://localhost:8000/redoc
- Base API: http://localhost:8000

### 3. Test the API

```bash
# Create a new todo
curl -X POST "http://localhost:8000/todos/" \
  -H "Content-Type: application/json" \
  -d '{"description": "Complete the todo app setup", "completed": false}'

# Get all todos
curl -X GET "http://localhost:8000/todos/"

# Update a todo
curl -X PUT "http://localhost:8000/todos/1" \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Delete a todo
curl -X DELETE "http://localhost:8000/todos/1"
```

## Running Tests

### Unit Tests

```bash
python -m pytest tests/unit/
```

### Integration Tests

```bash
python -m pytest tests/integration/
```

### All Tests

```bash
python -m pytest tests/
```

## API Endpoints

### Todo Items

- `POST /todos/` - Create a new todo item
- `GET /todos/` - Get all todo items
- `GET /todos/{id}` - Get a specific todo item
- `PUT /todos/{id}` - Update a todo item
- `DELETE /todos/{id}` - Delete a todo item

## Configuration Options

### Environment Variables

- `DATABASE_URL` - Database connection string
- `ENVIRONMENT` - Environment (development, staging, production)
- `PORT` - Port number for the server (default: 8000)

## Troubleshooting

### Common Issues

1. **Database Connection Error**:
   - Verify your database URL is correct
   - Ensure the database server is running
   - Check your credentials in the .env file

2. **Import Errors**:
   - Verify all dependencies are installed
   - Check that you're running from the correct directory
   - Ensure the virtual environment is activated

3. **Port Already in Use**:
   - Change the port in the uvicorn command
   - Kill any existing processes on the port: `lsof -i :8000` (Linux/Mac) or `netstat -ano | findstr :8000` (Windows)

## Next Steps

1. Implement the frontend interface
2. Add user authentication
3. Add more advanced features like categories or due dates
4. Set up deployment configuration
5. Add monitoring and logging