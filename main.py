import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from task_manager.task_utilis import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress

def main():
    while True:
        print("\n" + "="*40)
        print("TASK MANAGEMENT SYSTEM")
        print("="*40)
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        print("-"*40)
        
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            print("\n--- ADD NEW TASK ---")
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            add_task(title, description, due_date)
            
        elif choice == "2":
            print("\n--- MARK TASK AS COMPLETE ---")
            view_pending_tasks()
            if calculate_progress() < 100:
                try:
                    index = input("\nEnter the task number to mark as complete: ")
                    mark_task_as_complete(index)
                except KeyboardInterrupt:
                    print("\nOperation cancelled.")
            
        elif choice == "3":
            print("\n--- VIEW PENDING TASKS ---")
            view_pending_tasks()
            
        elif choice == "4":
            print("\n--- PROGRESS TRACKING ---")
            progress = calculate_progress()
            total_tasks = len(add_task.__defaults__[0])
            completed_tasks = sum(1 for task in add_task.__defaults__[0] if task["completed"])
            
            print(f"Total Tasks: {total_tasks}")
            print(f"Completed Tasks: {completed_tasks}")
            print(f"Progress: {progress}%")
            
            bar_length = 50
            filled_length = int(bar_length * progress / 100)
            bar = "█" * filled_length + "░" * (bar_length - filled_length)
            print(f"\n[{bar}] {progress}%")
            
        elif choice == "5":
            print("\nExiting the program...")
            print("Thank you for using the Task Management System!")
            break
            
        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")
            continue
        
        if choice != "5":
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()