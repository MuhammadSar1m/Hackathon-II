import asyncio
from src.storage.in_memory_storage import InMemoryStorage
from src.services.task_manager import TaskManager

async def test_advanced_features():
    # Create storage and task manager
    storage = InMemoryStorage()
    task_manager = TaskManager(storage)
    
    print("Testing Advanced Features...")
    
    # Create multiple tasks with different properties
    print("\n1. Creating multiple tasks...")
    task1 = await task_manager.create_task(
        title="High Priority Task",
        description="This is a high priority task",
        priority="high",
        tags=["work", "important"]
    )
    print(f"Created task: {task1.title} (Priority: {task1.priority})")
    
    task2 = await task_manager.create_task(
        title="Low Priority Task",
        description="This is a low priority task",
        priority="low",
        tags=["personal"]
    )
    print(f"Created task: {task2.title} (Priority: {task2.priority})")
    
    task3 = await task_manager.create_task(
        title="Medium Priority Task",
        description="This is a medium priority task",
        priority="medium",
        tags=["work"]
    )
    print(f"Created task: {task3.title} (Priority: {task3.priority})")
    
    # List all tasks
    print("\n2. Listing all tasks...")
    all_tasks = await task_manager.list_tasks()
    print(f"Found {len(all_tasks)} tasks")
    for t in all_tasks:
        print(f"  - {t.title} (Priority: {t.priority}, Tags: {t.tags})")
    
    # Filter tasks by priority
    print("\n3. Filtering tasks by priority (high)...")
    high_priority_tasks = await task_manager.filter_tasks(priority="high")
    print(f"Found {len(high_priority_tasks)} high priority tasks")
    for t in high_priority_tasks:
        print(f"  - {t.title}")
    
    # Filter tasks by tag
    print("\n4. Filtering tasks by tag (work)...")
    work_tasks = await task_manager.filter_tasks(tag="work")
    print(f"Found {len(work_tasks)} work tasks")
    for t in work_tasks:
        print(f"  - {t.title} (Tags: {t.tags})")
    
    # Search tasks
    print("\n5. Searching tasks for 'high'...")
    search_results = await task_manager.search_tasks("high")
    print(f"Found {len(search_results)} tasks matching 'high'")
    for t in search_results:
        print(f"  - {t.title}")
    
    # Sort tasks by priority
    print("\n6. Sorting tasks by priority...")
    all_tasks = await task_manager.list_tasks()
    sorted_tasks = await task_manager.sort_tasks(all_tasks, "priority", "desc")
    print("Tasks sorted by priority (high to low):")
    for t in sorted_tasks:
        print(f"  - {t.title} (Priority: {t.priority})")
    
    # Test recurring task functionality
    print("\n7. Testing recurring task functionality...")
    recurring_task = await task_manager.create_task(
        title="Daily Standup",
        description="Daily team standup meeting",
        recurrence_pattern={
            "frequency": "daily",
            "interval": 1
        }
    )
    print(f"Created recurring task: {recurring_task.title}")
    
    # Mark the recurring task as complete (this should generate a new instance)
    print("\n8. Marking recurring task as complete...")
    next_instance = await task_manager.mark_task_status(recurring_task.id, "completed")
    print(f"Next instance created: {next_instance.title if next_instance else 'None'}")
    
    # List all tasks again
    print("\n9. Listing all tasks after recurring task completion...")
    all_tasks = await task_manager.list_tasks()
    print(f"Found {len(all_tasks)} tasks")
    for t in all_tasks:
        print(f"  - {t.title} (Status: {t.status})")

if __name__ == "__main__":
    asyncio.run(test_advanced_features())