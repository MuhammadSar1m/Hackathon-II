# User Guide for Todo Application

## Overview
The Todo Application is a feature-rich task management system that supports basic task operations, task organization with priorities and tags, and intelligent features like recurring tasks and reminders.

## Getting Started

### Installation
1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python -m src.cli.main`

### Basic Commands
- `add "Task Title"` - Add a new task
- `list` - List all tasks
- `complete <task_id>` - Mark a task as complete
- `delete <task_id>` - Delete a task
- `update <task_id> --title "New Title"` - Update a task

## Advanced Features

### Task Organization
- **Filtering**: Use the `filter` command to filter tasks by status, priority, or tag
- **Searching**: Use the `search` command to find tasks by keyword
- **Sorting**: Use the `sort` command to sort tasks by various criteria
- **Priorities**: Assign priorities to tasks using the `priority` command
- **Tags**: Add tags to tasks using the `tag` command

### Intelligent Task Management
- **Recurring Tasks**: Create tasks that repeat using the `--recurrence` option when adding tasks
- **Due Dates**: Set due dates for tasks using the `--due-date` option
- **Reminders**: The system automatically schedules reminders for tasks with due dates

## API Usage
The application also provides a REST API for programmatic access. See the API Reference for details.