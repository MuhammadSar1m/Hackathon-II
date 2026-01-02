# API Contracts: Todo Application Evolution

## Task Management API

### Create Task
- **Endpoint**: `POST /api/tasks`
- **Request Body**:
  ```json
  {
    "title": "string (required)",
    "description": "string (optional)",
    "priority": "enum (optional): 'LOW', 'MEDIUM', 'HIGH'",
    "tags": "array of strings (optional)",
    "due_date": "ISO 8601 datetime string (optional)",
    "recurrence_pattern": {
      "frequency": "enum: 'DAILY', 'WEEKLY', 'MONTHLY', 'YEARLY'",
      "interval": "integer (default: 1)",
      "end_date": "ISO 8601 datetime string (optional)",
      "occurrence_count": "integer (optional)"
    }
  }
  ```
- **Response**: `201 Created`
  ```json
  {
    "id": "UUID string",
    "title": "string",
    "description": "string",
    "status": "enum: 'ACTIVE', 'COMPLETED'",
    "priority": "enum: 'LOW', 'MEDIUM', 'HIGH' or null",
    "tags": "array of strings",
    "due_date": "ISO 8601 datetime string or null",
    "created_at": "ISO 8601 datetime string",
    "completed_at": "ISO 8601 datetime string or null",
    "recurrence_pattern": "object or null"
  }
  ```
- **Validation**:
  - Title is required and not empty
  - Priority must be one of the allowed values if provided
  - Due date must be in the future if provided
  - Recurrence pattern must be valid if provided

### Get Task
- **Endpoint**: `GET /api/tasks/{id}`
- **Response**: `200 OK`
  ```json
  {
    "id": "UUID string",
    "title": "string",
    "description": "string",
    "status": "enum: 'ACTIVE', 'COMPLETED'",
    "priority": "enum: 'LOW', 'MEDIUM', 'HIGH' or null",
    "tags": "array of strings",
    "due_date": "ISO 8601 datetime string or null",
    "created_at": "ISO 8601 datetime string",
    "completed_at": "ISO 8601 datetime string or null",
    "recurrence_pattern": "object or null"
  }
  ```
- **Error Response**: `404 Not Found` if task doesn't exist

### Update Task
- **Endpoint**: `PUT /api/tasks/{id}`
- **Request Body**: Same as Create Task
- **Response**: `200 OK` with updated task object
- **Validation**: Same as Create Task

### Delete Task
- **Endpoint**: `DELETE /api/tasks/{id}`
- **Response**: `204 No Content`
- **Error Response**: `404 Not Found` if task doesn't exist

### List Tasks
- **Endpoint**: `GET /api/tasks`
- **Query Parameters**:
  - `status`: Filter by status ('ACTIVE', 'COMPLETED')
  - `priority`: Filter by priority ('LOW', 'MEDIUM', 'HIGH')
  - `tag`: Filter by tag (can be specified multiple times)
  - `search`: Search keyword for title/description
  - `sort`: Sort by ('title', 'due_date', 'priority', 'created_at', 'completed_at')
  - `order`: Sort order ('asc', 'desc')
  - `page`: Page number for pagination
  - `limit`: Number of items per page
- **Response**: `200 OK`
  ```json
  {
    "tasks": [
      {
        "id": "UUID string",
        "title": "string",
        "description": "string",
        "status": "enum: 'ACTIVE', 'COMPLETED'",
        "priority": "enum: 'LOW', 'MEDIUM', 'HIGH' or null",
        "tags": "array of strings",
        "due_date": "ISO 8601 datetime string or null",
        "created_at": "ISO 8601 datetime string",
        "completed_at": "ISO 8601 datetime string or null",
        "recurrence_pattern": "object or null"
      }
    ],
    "pagination": {
      "page": "integer",
      "limit": "integer",
      "total": "integer",
      "total_pages": "integer"
    }
  }
  ```

### Mark Task Complete/Incomplete
- **Endpoint**: `PATCH /api/tasks/{id}/status`
- **Request Body**:
  ```json
  {
    "status": "enum: 'ACTIVE', 'COMPLETED'"
  }
  ```
- **Response**: `200 OK` with updated task object
- **Validation**: Status must be one of the allowed values

## Recurring Task Management API

### Get Recurring Task Instances
- **Endpoint**: `GET /api/tasks/{id}/instances`
- **Query Parameters**:
  - `from_date`: ISO 8601 datetime string (optional)
  - `to_date`: ISO 8601 datetime string (optional)
- **Response**: `200 OK`
  ```json
  {
    "instances": [
      {
        "id": "UUID string",
        "title": "string",
        "description": "string",
        "status": "enum: 'ACTIVE', 'COMPLETED'",
        "priority": "enum: 'LOW', 'MEDIUM', 'HIGH' or null",
        "tags": "array of strings",
        "due_date": "ISO 8601 datetime string or null",
        "created_at": "ISO 8601 datetime string",
        "completed_at": "ISO 8601 datetime string or null"
      }
    ]
  }
  ```