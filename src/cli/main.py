import asyncio
import argparse
from ..storage.in_memory_storage import InMemoryStorage
from ..services.task_manager import TaskManager


class TodoCLI:
    """
    Main CLI application for the Todo Application.
    """
    
    def __init__(self):
        self.storage = InMemoryStorage()
        self.task_manager = TaskManager(self.storage)

    async def add_task(self, title: str, description: str = None, priority: str = None, tags: list = None, due_date: str = None, recurrence_frequency: str = None):
        """Add a new task."""
        # Prepare recurrence pattern if provided
        recurrence_pattern = None
        if recurrence_frequency:
            recurrence_pattern = {
                "frequency": recurrence_frequency,
                "interval": 1  # Default interval
            }

        task = await self.task_manager.create_task(
            title=title,
            description=description,
            priority=priority,
            tags=tags,
            due_date=due_date,
            recurrence_pattern=recurrence_pattern
        )
        print(f"Task added: {task.title} (ID: {task.id})")

    async def list_tasks(self):
        """List all tasks."""
        tasks = await self.task_manager.list_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                status = "✓" if task.status == "completed" else "○"
                print(f"{status} [{task.id}] {task.title}")
                if task.description:
                    print(f"    Description: {task.description}")

    async def complete_task(self, task_id: str):
        """Mark a task as complete."""
        task = await self.task_manager.mark_task_status(task_id, "completed")
        if task:
            print(f"Task marked as complete: {task.title}")
        else:
            print(f"Task with ID {task_id} not found.")

    async def delete_task(self, task_id: str):
        """Delete a task."""
        success = await self.task_manager.delete_task(task_id)
        if success:
            print(f"Task with ID {task_id} deleted successfully.")
        else:
            print(f"Task with ID {task_id} not found.")

    async def update_task(self, task_id: str, title: str = None, description: str = None):
        """Update a task."""
        # Get the current task
        current_task = await self.task_manager.get_task(task_id)
        if not current_task:
            print(f"Task with ID {task_id} not found.")
            return

        # Prepare update data
        update_data = {}
        if title is not None:
            update_data['title'] = title
        if description is not None:
            update_data['description'] = description

        # Update the task
        updated_task = await self.task_manager.update_task(task_id, **update_data)
        print(f"Task updated: {updated_task.title}")

    async def search_tasks(self, query: str):
        """Search tasks by keyword."""
        tasks = await self.task_manager.search_tasks(query)
        if not tasks:
            print(f"No tasks found matching '{query}'.")
        else:
            print(f"Found {len(tasks)} task(s) matching '{query}':")
            for task in tasks:
                status = "✓" if task.status == "completed" else "○"
                print(f"{status} [{task.id}] {task.title}")

    async def filter_tasks(self, status: str = None, priority: str = None, tag: str = None):
        """Filter tasks by status, priority, or tag."""
        tasks = await self.task_manager.list_tasks(status=status, priority=priority, tag=tag)
        if not tasks:
            print("No tasks found matching the filters.")
        else:
            print(f"Found {len(tasks)} task(s) matching the filters:")
            for task in tasks:
                status = "✓" if task.status == "completed" else "○"
                print(f"{status} [{task.id}] {task.title} (Priority: {task.priority or 'N/A'}, Tags: {', '.join(task.tags) or 'N/A'})")

    async def sort_tasks(self, sort_by: str, order: str = "asc"):
        """Sort tasks by various criteria."""
        all_tasks = await self.task_manager.list_tasks()
        sorted_tasks = await self.task_manager.sort_tasks(all_tasks, sort_by, order)

        if not sorted_tasks:
            print("No tasks to sort.")
        else:
            print(f"Tasks sorted by {sort_by} ({order}):")
            for task in sorted_tasks:
                status = "✓" if task.status == "completed" else "○"
                print(f"{status} [{task.id}] {task.title}")

    async def assign_priority(self, task_id: str, priority: str):
        """Assign priority to a task."""
        task = await self.task_manager.assign_priority(task_id, priority)
        if task:
            print(f"Priority '{priority}' assigned to task: {task.title}")
        else:
            print(f"Task with ID {task_id} not found.")

    async def add_tags(self, task_id: str, tags: list):
        """Add tags to a task."""
        task = await self.task_manager.add_tags(task_id, tags)
        if task:
            print(f"Tags '{', '.join(tags)}' added to task: {task.title}")
        else:
            print(f"Task with ID {task_id} not found.")

    def show_help(self):
        """Show available commands."""
        print("Available commands:")
        print("  add <title> [description] --priority --tags --due-date --recurrence")
        print("                                - Add a new task with optional priority, tags, due date, and recurrence")
        print("  list                          - List all tasks")
        print("  complete <task_id>            - Mark a task as complete")
        print("  delete <task_id>              - Delete a task")
        print("  update <task_id> [title] [description] - Update a task")
        print("  search <keyword>              - Search tasks by keyword")
        print("  filter [status] [priority] [tag] - Filter tasks by criteria")
        print("  sort <field> [order]          - Sort tasks by field (title, due_date, priority, created_at)")
        print("  priority <task_id> <priority> - Assign priority to task (high, medium, low)")
        print("  tag <task_id> <tag1> [tag2]... - Add tags to task")
        print("  help                          - Show this help message")

    async def run(self, args):
        """Run the CLI command."""
        if args.command == "add":
            await self.add_task(
                args.title,
                args.description,
                args.priority,
                args.tags,
                args.due_date,
                args.recurrence
            )
        elif args.command == "list":
            await self.list_tasks()
        elif args.command == "complete":
            await self.complete_task(args.task_id)
        elif args.command == "delete":
            await self.delete_task(args.task_id)
        elif args.command == "update":
            await self.update_task(args.task_id, args.title, args.description)
        elif args.command == "search":
            await self.search_tasks(args.query)
        elif args.command == "filter":
            await self.filter_tasks(args.status, args.priority, args.tag)
        elif args.command == "sort":
            order = args.order if args.order else "asc"
            await self.sort_tasks(args.field, order)
        elif args.command == "priority":
            await self.assign_priority(args.task_id, args.priority)
        elif args.command == "tag":
            await self.add_tags(args.task_id, args.tags)
        elif args.command == "help":
            self.show_help()
        else:
            print(f"Unknown command: {args.command}")
            self.show_help()


def main():
    """Main entry point for the CLI application."""
    parser = argparse.ArgumentParser(description="Todo Application CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument("description", nargs="?", help="Task description")
    add_parser.add_argument("--priority", choices=["high", "medium", "low"], help="Task priority")
    add_parser.add_argument("--tags", nargs="*", help="Task tags")
    add_parser.add_argument("--due-date", help="Task due date (ISO format)")
    add_parser.add_argument("--recurrence", choices=["daily", "weekly", "monthly", "yearly"], help="Task recurrence pattern")

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("task_id", help="Task ID to complete")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("task_id", help="Task ID to delete")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("task_id", help="Task ID to update")
    update_parser.add_argument("--title", help="New title")
    update_parser.add_argument("--description", help="New description")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search tasks by keyword")
    search_parser.add_argument("query", help="Search query")

    # Filter command
    filter_parser = subparsers.add_parser("filter", help="Filter tasks by criteria")
    filter_parser.add_argument("--status", help="Filter by status (active, completed)")
    filter_parser.add_argument("--priority", help="Filter by priority (high, medium, low)")
    filter_parser.add_argument("--tag", help="Filter by tag")

    # Sort command
    sort_parser = subparsers.add_parser("sort", help="Sort tasks by field")
    sort_parser.add_argument("field", help="Field to sort by (title, due_date, priority, created_at)")
    sort_parser.add_argument("--order", choices=["asc", "desc"], default="asc", help="Sort order (asc or desc)")

    # Priority command
    priority_parser = subparsers.add_parser("priority", help="Assign priority to a task")
    priority_parser.add_argument("task_id", help="Task ID")
    priority_parser.add_argument("priority", choices=["high", "medium", "low"], help="Priority level")

    # Tag command
    tag_parser = subparsers.add_parser("tag", help="Add tags to a task")
    tag_parser.add_argument("task_id", help="Task ID")
    tag_parser.add_argument("tags", nargs="+", help="Tags to add")

    # Help command
    subparsers.add_parser("help", help="Show help message")

    args = parser.parse_args()

    # If no command is provided, show help
    if not args.command:
        parser.print_help()
        return

    # Run the CLI application
    cli = TodoCLI()
    asyncio.run(cli.run(args))


if __name__ == "__main__":
    main()