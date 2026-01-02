# Quickstart Guide: Todo Application Evolution

## Getting Started

This guide will help you set up and run the Todo Application locally.

### Prerequisites

- Python 3.11 or higher
- pip (Python package installer)
- Git (for version control)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

#### Console Application (Phase I)

1. Navigate to the CLI directory:
   ```bash
   cd src/cli
   ```

2. Run the application:
   ```bash
   python main.py
   ```

#### Web API (Phase II+)

1. Navigate to the API directory:
   ```bash
   cd src/api
   ```

2. Run the FastAPI application:
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at `http://localhost:8000`.

### Basic Usage

#### Console Application Commands

- `add "task title"` - Add a new task
- `list` - List all tasks
- `complete <task_id>` - Mark a task as complete
- `delete <task_id>` - Delete a task
- `update <task_id> "new title"` - Update a task
- `search "keyword"` - Search tasks by keyword
- `help` - Show available commands

#### API Usage

The API provides endpoints for all task operations. See the API contracts in `specs/001-todo-evolution/contracts/` for detailed information.

### Running Tests

To run the unit tests:
```bash
pytest tests/unit/
```

To run the integration tests:
```bash
pytest tests/integration/
```

To run all tests:
```bash
pytest
```

### Configuration

The application can be configured using environment variables:

- `STORAGE_TYPE`: Set to `in_memory` for in-memory storage (default) or `database` for database storage
- `DATABASE_URL`: Database connection string (required when STORAGE_TYPE is database)
- `LOG_LEVEL`: Set the logging level (default: INFO)

### Development

For development, you can run the application in development mode with auto-reload:

```bash
# For CLI
python -m src.cli.main

# For API
uvicorn src.api.main:app --reload --host 0.0.0.0 --port 8000
```

### Architecture Overview

The application follows a modular architecture with clear separation of concerns:

- **Models**: Define the data structures (Task, TaskStatus, etc.)
- **Services**: Contain the business logic (TaskManager, RecurringTaskService)
- **Controllers**: Handle API requests and user interactions
- **Storage**: Abstract data persistence layer with multiple implementations
- **Utils**: Common utilities and helpers

This architecture allows for easy evolution from the basic console application to a full-featured web application with advanced features like recurring tasks and reminders.