from typing import List, Optional
from fastapi import APIRouter, HTTPException
from .models.task import Task
from .services.task_manager import TaskManager


class TaskController:
    """
    Handles API requests and coordinates between Model and Manager.
    """
    
    def __init__(self, task_manager: TaskManager):
        self.task_manager = task_manager
        self.router = APIRouter()

        # Define API endpoints
        self.router.add_api_route("/tasks", self.create_task, methods=["POST"], response_model=Task)
        self.router.add_api_route("/tasks/{task_id}", self.get_task, methods=["GET"], response_model=Task)
        self.router.add_api_route("/tasks/{task_id}", self.update_task, methods=["PUT"], response_model=Task)
        self.router.add_api_route("/tasks/{task_id}", self.delete_task, methods=["DELETE"])
        self.router.add_api_route("/tasks", self.list_tasks, methods=["GET"])
        self.router.add_api_route("/tasks/{task_id}/status", self.mark_task_status, methods=["PATCH"], response_model=Task)
        # Recurring task endpoints
        self.router.add_api_route("/tasks/{task_id}/instances", self.get_recurring_instances, methods=["GET"])

    async def create_task(
        self,
        title: str,
        description: Optional[str] = None,
        priority: Optional[str] = None,
        tags: Optional[List[str]] = None,
        due_date: Optional[str] = None,
        recurrence_pattern: Optional[dict] = None
    ) -> Task:
        """Create a new task."""
        try:
            task = await self.task_manager.create_task(
                title=title,
                description=description,
                priority=priority,
                tags=tags,
                due_date=due_date,
                recurrence_pattern=recurrence_pattern
            )
            return task
        except Exception as e:
            raise HTTPException(status_code=400, detail=str(e))

    async def get_task(self, task_id: str) -> Task:
        """Retrieve a task by ID."""
        task = await self.task_manager.get_task(task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    async def update_task(self, task_id: str, task: Task) -> Task:
        """Update an existing task."""
        updated_task = await self.task_manager.update_task(task_id, **task.dict(exclude={'id'}))
        if not updated_task:
            raise HTTPException(status_code=404, detail="Task not found")
        return updated_task

    async def delete_task(self, task_id: str) -> dict:
        """Delete a task by ID."""
        success = await self.task_manager.delete_task(task_id)
        if not success:
            raise HTTPException(status_code=404, detail="Task not found")
        return {"message": "Task deleted successfully"}

    async def list_tasks(
        self,
        status: Optional[str] = None,
        priority: Optional[str] = None,
        tag: Optional[str] = None,
        search: Optional[str] = None,
        sort: Optional[str] = None,
        order: Optional[str] = "asc"
    ) -> dict:
        """List tasks with optional filtering and sorting."""
        tasks = await self.task_manager.list_tasks(status, priority, tag, search)

        # Apply sorting if requested
        if sort:
            tasks = await self.task_manager.sort_tasks(tasks, sort, order)

        # For pagination, we would add that logic here
        return {"tasks": tasks, "pagination": {"total": len(tasks)}}

    async def mark_task_status(self, task_id: str, status: str) -> Task:
        """Mark a task as complete or incomplete."""
        task = await self.task_manager.mark_task_status(task_id, status)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    async def get_recurring_instances(
        self,
        task_id: str,
        from_date: Optional[str] = None,
        to_date: Optional[str] = None
    ) -> dict:
        """Get recurring task instances within a date range."""
        from datetime import datetime
        from .services.recurring_task_service import RecurringTaskService

        # Initialize the recurring task service
        recurring_service = RecurringTaskService(self.task_manager.storage)

        # Convert string dates to datetime objects if provided
        start_date = None
        end_date = None

        if from_date:
            try:
                start_date = datetime.fromisoformat(from_date.replace('Z', '+00:00'))
            except ValueError:
                raise HTTPException(status_code=400, detail="Invalid from_date format. Use ISO 8601 format.")

        if to_date:
            try:
                end_date = datetime.fromisoformat(to_date.replace('Z', '+00:00'))
            except ValueError:
                raise HTTPException(status_code=400, detail="Invalid to_date format. Use ISO 8601 format.")

        # Get recurring instances
        instances = await recurring_service.get_recurring_instances(task_id, start_date, end_date)

        return {"instances": instances}