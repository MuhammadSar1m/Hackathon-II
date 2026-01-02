# Data Model: Todo Application Evolution

## Core Entities

### Task
The core entity representing a todo item with properties that support all three levels of complexity.

**Fields**:
- `id: UUID` - Unique identifier for the task
- `title: str` - Title of the task (required)
- `description: str` - Optional description of the task
- `status: TaskStatus` - Current status of the task (active/completed)
- `priority: Priority` - Priority level (high/medium/low), optional
- `tags: List[str]` - List of tags/categories, optional
- `due_date: datetime` - Due date and time, optional
- `created_at: datetime` - Timestamp when task was created
- `completed_at: datetime` - Timestamp when task was completed, optional
- `recurrence_pattern: RecurrencePattern` - Recurrence configuration, optional

**Validation Rules**:
- Title must not be empty
- Status must be one of the defined TaskStatus values
- Priority must be one of the defined Priority values (if provided)
- Due date must be in the future (if provided)
- Recurrence pattern must be valid (if provided)

**State Transitions**:
- `active` → `completed` when task is marked as complete
- `completed` → `active` when task is marked as incomplete
- When a recurring task is completed, a new instance is created based on the recurrence pattern

### TaskStatus (Enum)
Enumeration for task status values.

**Values**:
- `ACTIVE` - Task is pending completion
- `COMPLETED` - Task has been completed

### Priority (Enum)
Enumeration for task priority levels.

**Values**:
- `LOW` - Low priority task
- `MEDIUM` - Medium priority task
- `HIGH` - High priority task

### RecurrencePattern
Configuration for recurring tasks.

**Fields**:
- `frequency: RecurrenceFrequency` - How often the task recurs
- `interval: int` - Interval multiplier (e.g., every 2 weeks)
- `end_date: datetime` - Optional end date for recurrence
- `occurrence_count: int` - Optional maximum number of occurrences

### RecurrenceFrequency (Enum)
Enumeration for recurrence frequency values.

**Values**:
- `DAILY` - Task recurs daily
- `WEEKLY` - Task recurs weekly
- `MONTHLY` - Task recurs monthly
- `YEARLY` - Task recurs yearly

## Relationships

### Task to Tags
- A Task can have multiple Tags (many-to-many relationship)
- Tags are stored as a list of strings in the Task entity

### Task to Recurrence
- A Task can have zero or one RecurrencePattern
- When a recurring Task is completed, a new Task is created based on the RecurrencePattern

## Data Access Patterns

### Basic Operations (Level 1)
- Create task: Insert new task into storage
- Read task: Retrieve task by ID
- Update task: Modify task properties
- Delete task: Remove task from storage
- List tasks: Retrieve all tasks

### Intermediate Operations (Level 2)
- Filter tasks: Retrieve tasks matching specific criteria (status, priority, tags)
- Search tasks: Find tasks by keyword in title or description
- Sort tasks: Order tasks by due date, priority, or alphabetically

### Advanced Operations (Level 3)
- Handle recurring tasks: Generate new instances when recurring tasks are completed
- Manage due dates: Track and trigger actions for due tasks
- Process reminders: Schedule and deliver time-based notifications