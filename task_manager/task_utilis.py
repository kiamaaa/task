from .validation import validate_task_title, validate_task_description, validate_due_date

tasks = []

def add_task(title, description, due_date, tasks=tasks):
    try:
        validated_title = validate_task_title(title)
        validated_description = validate_task_description(description)
        validated_due_date = validate_due_date(due_date)
        
        task = {
            "title": validated_title,
            "description": validated_description,
            "due_date": validated_due_date,
            "completed": False
        }
        
        tasks.append(task)
        print("Task added successfully!")
        return task
    except ValueError as e:
        print(f"Error: {e}")
        return None

def mark_task_as_complete(index, tasks=tasks):
    try:
        index = int(index) - 1
        
        if index < 0 or index >= len(tasks):
            print("Error: Invalid task index")
            return False
        
        if tasks[index]["completed"]:
            print("Task is already completed!")
            return False
        
        tasks[index]["completed"] = True
        print("Task marked as complete!")
        return True
    except ValueError:
        print("Error: Please enter a valid number")
        return False

def view_pending_tasks(tasks=tasks):
    pending_tasks = [task for task in tasks if not task["completed"]]
    
    if not pending_tasks:
        print("\nNo pending tasks found!")
        return
    
    print("\n" + "="*60)
    print("PENDING TASKS")
    print("="*60)
    
    for i, task in enumerate(tasks):
        if not task["completed"]:
            print(f"{i+1}. {task['title']}")
            print(f"   Description: {task['description']}")
            print(f"   Due Date: {task['due_date']}")
            print("-" * 40)

def calculate_progress(tasks=tasks):
    if not tasks:
        return 0.0
    
    total_tasks = len(tasks)
    completed_tasks = sum(1 for task in tasks if task["completed"])
    progress = (completed_tasks / total_tasks) * 100
    
    return round(progress, 2)