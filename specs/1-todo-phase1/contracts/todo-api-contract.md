# API Contract: Todo List Operations

**Feature**: Todo List Core Functionality
**Date**: 2025-12-31
**Related Spec**: [specs/1-todo-phase1/spec.md](specs/1-todo-phase1/spec.md)

## Overview

This document defines the API contracts for the todo list functionality, specifying the expected request/response formats and behaviors.

## Base URL

`http://localhost:8000/api/v1` (or as configured)

## Common Headers

- `Content-Type: application/json`
- `Accept: application/json`

## API Endpoints

### 1. Create Todo Item

**Endpoint**: `POST /todos`

**Description**: Creates a new todo item.

**Request**:
```json
{
  "description": "string (1-500 characters, required)",
  "completed": "boolean (optional, default: false)"
}
```

**Response** (201 Created):
```json
{
  "id": "integer (auto-generated)",
  "description": "string",
  "completed": "boolean",
  "created_at": "datetime (ISO 8601 format)",
  "updated_at": "datetime (ISO 8601 format)"
}
```

**Validation**:
- Description must be 1-500 characters
- Description cannot be empty or whitespace-only
- Completed defaults to false if not provided

**Error Responses**:
- 400 Bad Request: Invalid input (empty description, too long)
- 422 Unprocessable Entity: Invalid field types

### 2. Get All Todo Items

**Endpoint**: `GET /todos`

**Description**: Retrieves all todo items.

**Query Parameters**:
- `completed` (optional): Filter by completion status (true/false)
- `limit` (optional): Maximum number of items to return
- `offset` (optional): Number of items to skip (for pagination)

**Response** (200 OK):
```json
[
  {
    "id": "integer",
    "description": "string",
    "completed": "boolean",
    "created_at": "datetime (ISO 8601 format)",
    "updated_at": "datetime (ISO 8601 format)"
  }
]
```

**Error Responses**:
- 500 Internal Server Error: Database connection issues

### 3. Get Todo Item by ID

**Endpoint**: `GET /todos/{id}`

**Description**: Retrieves a specific todo item by its ID.

**Path Parameters**:
- `id`: integer (required) - The ID of the todo item

**Response** (200 OK):
```json
{
  "id": "integer",
  "description": "string",
  "completed": "boolean",
  "created_at": "datetime (ISO 8601 format)",
  "updated_at": "datetime (ISO 8601 format)"
}
```

**Error Responses**:
- 404 Not Found: Todo item with the specified ID does not exist
- 400 Bad Request: Invalid ID format

### 4. Update Todo Item

**Endpoint**: `PUT /todos/{id}`

**Description**: Updates an existing todo item.

**Path Parameters**:
- `id`: integer (required) - The ID of the todo item

**Request**:
```json
{
  "description": "string (1-500 characters, optional)",
  "completed": "boolean (optional)"
}
```

**Response** (200 OK):
```json
{
  "id": "integer",
  "description": "string",
  "completed": "boolean",
  "created_at": "datetime (ISO 8601 format)",
  "updated_at": "datetime (ISO 8601 format)"
}
```

**Validation**:
- If description is provided, it must be 1-500 characters
- If description is provided, it cannot be empty or whitespace-only

**Error Responses**:
- 404 Not Found: Todo item with the specified ID does not exist
- 400 Bad Request: Invalid input (empty description, too long)
- 422 Unprocessable Entity: Invalid field types

### 5. Delete Todo Item

**Endpoint**: `DELETE /todos/{id}`

**Description**: Deletes a specific todo item by its ID.

**Path Parameters**:
- `id`: integer (required) - The ID of the todo item

**Response** (200 OK):
```json
{
  "message": "Todo deleted successfully"
}
```

**Error Responses**:
- 404 Not Found: Todo item with the specified ID does not exist
- 400 Bad Request: Invalid ID format

## Error Response Format

All error responses follow this format:

```json
{
  "detail": "string (error message)"
}
```

## Data Validation Rules

### Todo Item Description
- Required field
- Minimum length: 1 character
- Maximum length: 500 characters
- Cannot be empty or whitespace-only

### Todo Item Completion Status
- Boolean value (true/false)
- Optional for updates, defaults to false for creation

### ID Validation
- Positive integer
- Must exist in the database
- Valid range: 1 to 2^31-1

## Authentication

No authentication required for this phase. Authentication will be implemented in a future phase.

## Rate Limiting

No rate limiting applied in this phase. Will be implemented in a future phase.

## Versioning

API versioning is done through the URL path (e.g., `/api/v1/`). This is version 1 of the API.