import asyncio
from src.storage.in_memory_storage import InMemoryStorage
from src.services.task_manager import TaskManager

async def test_task_operations():
    # Create storage and task manager
    storage = InMemoryStorage()
    task_manager = TaskManager(storage)
    
    print("Testing Task Operations...")
    
    # Create a task
    print("\n1. Creating a task...")
    task = await task_manager.create_task(
        title="Test Task",
        description="This is a test task",
        priority="high"
    )
    print(f"Created task: {task.title} (ID: {task.id})")
    
    # List tasks
    print("\n2. Listing tasks...")
    tasks = await task_manager.list_tasks()
    print(f"Found {len(tasks)} tasks")
    for t in tasks:
        print(f"  - {t.title} (Status: {t.status})")
    
    # Update the task
    print("\n3. Updating the task...")
    updated_task = await task_manager.update_task(
        task_id=task.id,
        title="Updated Test Task",
        description="This is an updated test task"
    )
    print(f"Updated task: {updated_task.title}")
    
    # Mark task as complete
    print("\n4. Marking task as complete...")
    completed_task = await task_manager.mark_task_status(task_id=task.id, status="completed")
    print(f"Task marked as: {completed_task.status}")
    
    # List tasks again
    print("\n5. Listing tasks after completion...")
    tasks = await task_manager.list_tasks()
    print(f"Found {len(tasks)} tasks")
    for t in tasks:
        print(f"  - {t.title} (Status: {t.status})")
    
    # Delete the task
    print("\n6. Deleting the task...")
    success = await task_manager.delete_task(task.id)
    print(f"Task deleted: {success}")
    
    # List tasks again
    print("\n7. Listing tasks after deletion...")
    tasks = await task_manager.list_tasks()
    print(f"Found {len(tasks)} tasks")

if __name__ == "__main__":
    asyncio.run(test_task_operations())