# API Reference for Todo Application

## Overview
This document provides a reference for the API endpoints available in the Todo Application.

## Base URL
All API endpoints are relative to `/api` unless otherwise specified.

## Authentication
This API does not require authentication for the basic implementation.

## Endpoints

### Create Task
- **Endpoint**: `POST /tasks`
- **Description**: Creates a new task
- **Request Body**:
  ```json
  {
    "title": "string (required)",
    "description": "string (optional)",
    "priority": "enum (optional): 'high', 'medium', 'low'",
    "tags": "array of strings (optional)",
    "due_date": "ISO 8601 datetime string (optional)",
    "recurrence_pattern": {
      "frequency": "enum: 'daily', 'weekly', 'monthly', 'yearly'",
      "interval": "integer (default: 1)",
      "end_date": "ISO 8601 datetime string (optional)",
      "occurrence_count": "integer (optional)"
    }
  }
  ```
- **Response**: Returns the created task object with a 201 status code

### Get Task
- **Endpoint**: `GET /tasks/{task_id}`
- **Description**: Retrieves a task by its ID
- **Response**: Returns the task object with a 200 status code, or 404 if not found

### Update Task
- **Endpoint**: `PUT /tasks/{task_id}`
- **Description**: Updates an existing task
- **Request Body**: Same as Create Task
- **Response**: Returns the updated task object with a 200 status code, or 404 if not found

### Delete Task
- **Endpoint**: `DELETE /tasks/{task_id}`
- **Description**: Deletes a task by its ID
- **Response**: Returns 204 on success, or 404 if not found

### List Tasks
- **Endpoint**: `GET /tasks`
- **Description**: Lists all tasks with optional filtering and sorting
- **Query Parameters**:
  - `status`: Filter by status ('active', 'completed')
  - `priority`: Filter by priority ('high', 'medium', 'low')
  - `tag`: Filter by tag
  - `search`: Search keyword for title/description
  - `sort`: Sort by ('title', 'due_date', 'priority', 'created_at', 'completed_at')
  - `order`: Sort order ('asc', 'desc')
- **Response**: Returns a list of tasks with pagination info

### Mark Task Status
- **Endpoint**: `PATCH /tasks/{task_id}/status`
- **Description**: Marks a task as complete or active
- **Request Body**:
  ```json
  {
    "status": "enum: 'active', 'completed'"
  }
  ```
- **Response**: Returns the updated task object with a 200 status code, or 404 if not found

### Get Recurring Task Instances
- **Endpoint**: `GET /tasks/{task_id}/instances`
- **Description**: Gets all instances of a recurring task within a date range
- **Query Parameters**:
  - `from_date`: ISO 8601 datetime string (optional)
  - `to_date`: ISO 8601 datetime string (optional)
- **Response**: Returns a list of task instances