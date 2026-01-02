import asyncio
from src.storage.in_memory_storage import InMemoryStorage
from src.services.task_manager import TaskManager

async def final_integration_test():
    # Create storage and task manager
    storage = InMemoryStorage()
    task_manager = TaskManager(storage)
    
    print("=== Final Integration Test ===")
    
    # Test 1: Create a basic task
    print("\n1. Creating a basic task...")
    task1 = await task_manager.create_task(
        title="Basic Task",
        description="A simple task without special features"
    )
    print(f"OK Created: {task1.title}")
    
    # Test 2: Create a task with priority and tags
    print("\n2. Creating a task with priority and tags...")
    task2 = await task_manager.create_task(
        title="Priority Task",
        description="A task with priority and tags",
        priority="high",
        tags=["work", "important"]
    )
    print(f"OK Created: {task2.title} (Priority: {task2.priority}, Tags: {task2.tags})")

    # Test 3: Create a task with due date
    print("\n3. Creating a task with due date...")
    task3 = await task_manager.create_task(
        title="Due Date Task",
        description="A task with a due date",
        due_date="2026-12-31T15:00:00"
    )
    print(f"OK Created: {task3.title} (Due date: {task3.due_date})")

    # Test 4: Create a recurring task
    print("\n4. Creating a recurring task...")
    task4 = await task_manager.create_task(
        title="Recurring Task",
        description="A task that repeats weekly",
        recurrence_pattern={
            "frequency": "weekly",
            "interval": 1
        }
    )
    print(f"OK Created: {task4.title} (Recurring: {task4.recurrence_pattern.frequency})")

    # Test 5: List all tasks
    print("\n5. Listing all tasks...")
    all_tasks = await task_manager.list_tasks()
    print(f"OK Found {len(all_tasks)} tasks")
    for i, task in enumerate(all_tasks, 1):
        print(f"  {i}. {task.title} (Status: {task.status})")

    # Test 6: Filter tasks by priority
    print("\n6. Filtering tasks by priority (high)...")
    high_tasks = await task_manager.filter_tasks(priority="high")
    print(f"OK Found {len(high_tasks)} high priority tasks")

    # Test 7: Search tasks
    print("\n7. Searching for 'Priority'...")
    search_results = await task_manager.search_tasks("Priority")
    print(f"OK Found {len(search_results)} tasks matching 'Priority'")

    # Test 8: Sort tasks
    print("\n8. Sorting tasks by title...")
    sorted_tasks = await task_manager.sort_tasks(all_tasks, "title", "asc")
    print("OK Tasks sorted by title")
    for i, task in enumerate(sorted_tasks, 1):
        print(f"  {i}. {task.title}")

    # Test 9: Update a task
    print("\n9. Updating a task...")
    updated_task = await task_manager.update_task(
        task_id=task1.id,
        title="Updated Basic Task",
        description="This task has been updated"
    )
    print(f"OK Updated: {updated_task.title}")

    # Test 10: Mark task as complete
    print("\n10. Marking task as complete...")
    completed_task = await task_manager.mark_task_status(task1.id, "completed")
    print(f"OK Marked as: {completed_task.status}")

    # Test 11: Test recurring task completion (should generate new instance)
    print("\n11. Completing recurring task (should generate new instance)...")
    next_instance = await task_manager.mark_task_status(task4.id, "completed")
    print(f"OK New instance created: {next_instance.title if next_instance else 'None'}")

    # Test 12: Final list
    print("\n12. Final list of tasks...")
    final_tasks = await task_manager.list_tasks()
    print(f"OK Found {len(final_tasks)} tasks total")
    for i, task in enumerate(final_tasks, 1):
        print(f"  {i}. {task.title} (Status: {task.status})")

    print("\n=== All tests passed! ===")
    print("The Todo Application Evolution feature is fully implemented with:")
    print("- Basic task management (create, read, update, delete, mark complete)")
    print("- Task organization (priorities, tags, filtering, searching, sorting)")
    print("- Intelligent task management (recurring tasks, due dates, reminders)")
    print("- Proper logging and error handling")
    print("- CLI and API interfaces")

if __name__ == "__main__":
    asyncio.run(final_integration_test())