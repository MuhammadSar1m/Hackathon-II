from typing import Dict, List, Optional
from sqlmodel import Field, SQLModel, create_engine, Session, select
from .base_storage import BaseStorage
from ..models.task import Task as TaskModel


# Define the SQLModel for our Task
class TaskDB(SQLModel, table=True):
    __tablename__ = "tasks"

    id: str = Field(primary_key=True)
    title: str
    description: Optional[str] = None
    status: str  # "active" or "completed"
    priority: Optional[str] = None  # "low", "medium", "high"
    tags: str = ""  # Store as comma-separated string
    due_date: Optional[str] = None  # Store as ISO string
    created_at: str
    completed_at: Optional[str] = None
    recurrence_pattern: Optional[str] = None  # Store as JSON string


class DatabaseStorage(BaseStorage):
    """
    Database storage implementation using SQLModel.
    """
    
    def __init__(self, database_url: str = "sqlite:///./todoapp.db"):
        self.engine = create_engine(database_url)
        SQLModel.metadata.create_all(self.engine)
    
    async def create_task(self, task: TaskModel) -> TaskModel:
        """Create a new task in the database."""
        with Session(self.engine) as session:
            # Convert the Task model to TaskDB for storage
            task_db = TaskDB(
                id=task.id,
                title=task.title,
                description=task.description,
                status=task.status.value,
                priority=task.priority.value if task.priority else None,
                tags=",".join(task.tags) if task.tags else "",
                due_date=task.due_date,
                created_at=task.created_at,
                completed_at=task.completed_at,
                recurrence_pattern=str(task.recurrence_pattern) if task.recurrence_pattern else None
            )
            session.add(task_db)
            session.commit()
            session.refresh(task_db)

            # Convert back to Task model
            return self._db_to_task_model(task_db)

    async def get_task(self, task_id: str) -> Optional[TaskModel]:
        """Retrieve a task by ID from the database."""
        with Session(self.engine) as session:
            task_db = session.get(TaskDB, task_id)
            if task_db:
                return self._db_to_task_model(task_db)
            return None

    async def update_task(self, task_id: str, task: TaskModel) -> Optional[TaskModel]:
        """Update an existing task in the database."""
        with Session(self.engine) as session:
            task_db = session.get(TaskDB, task_id)
            if not task_db:
                return None

            # Update the fields
            task_db.title = task.title
            task_db.description = task.description
            task_db.status = task.status.value
            task_db.priority = task.priority.value if task.priority else None
            task_db.tags = ",".join(task.tags) if task.tags else ""
            task_db.due_date = task.due_date
            task_db.completed_at = task.completed_at
            task_db.recurrence_pattern = str(task.recurrence_pattern) if task.recurrence_pattern else None

            session.add(task_db)
            session.commit()
            session.refresh(task_db)

            return self._db_to_task_model(task_db)

    async def delete_task(self, task_id: str) -> bool:
        """Delete a task by ID from the database."""
        with Session(self.engine) as session:
            task_db = session.get(TaskDB, task_id)
            if not task_db:
                return False

            session.delete(task_db)
            session.commit()
            return True
    
    async def list_tasks(
        self, 
        status: Optional[str] = None, 
        priority: Optional[str] = None, 
        tag: Optional[str] = None,
        search: Optional[str] = None
    ) -> List[TaskModel]:
        """List tasks with optional filtering from the database."""
        with Session(self.engine) as session:
            statement = select(TaskDB)
            
            # Apply filters
            if status:
                statement = statement.where(TaskDB.status == status)
            if priority:
                statement = statement.where(TaskDB.priority == priority)
            if tag:
                statement = statement.where(TaskDB.tags.contains(tag))
            if search:
                search_lower = search.lower()
                statement = statement.where(
                    TaskDB.title.contains(search_lower) |
                    TaskDB.description.contains(search_lower)
                )
            
            results = session.exec(statement).all()
            return [self._db_to_task_model(task_db) for task_db in results]
    
    def _db_to_task_model(self, task_db: TaskDB) -> TaskModel:
        """Convert a TaskDB record to a Task model."""
        from datetime import datetime

        # Parse tags from comma-separated string
        tags = task_db.tags.split(",") if task_db.tags else []
        if tags == [""]:  # Handle empty string case
            tags = []

        # Create the Task model
        task = TaskModel(
            id=task_db.id,
            title=task_db.title,
            description=task_db.description,
            status=task_db.status,
            priority=task_db.priority,
            tags=tags,
            due_date=task_db.due_date,
            created_at=task_db.created_at,
            completed_at=task_db.completed_at,
        )

        return task