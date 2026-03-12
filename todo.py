import json
import os
import uuid

class Task:
    def __init__(self, title, priority="Medium"):
        self.id = str(uuid.uuid4())[:8] 
        self.title = title
        self.priority = priority
        self.completed = False
    def __repr__(self):
        status = "V" if self.completed else "X"
        return f"[{status}] {self.title} (Priority: {self.priority})"
    
class TodoManager:
    def __init__(self):
        self.tasks = []
    
    def add_task(self, title, priority="Medium"):
        task = Task(title, priority)
        self.tasks.append(task)
        print(f"Added task: {task}")
    
    def show_tasks(self):
        if not self.tasks:
            print("No tasks to show.")
            return
        print("\nTo-Do List:")
        for index, task in enumerate(self.tasks, start=1):
            print(f"{index}. {task}")
    
    def mark_task_completed(self, index):
        if 0 <= index < len(self.tasks):
            self.tasks[index].completed = True
            print(f"Task at index {index} marked as completed.")
            return True
        else:
            print(f"Invalid index: {index}")
        return False

    def remove_task(self, index):
        if 0 <= index < len(self.tasks):
            removed_task = self.tasks.pop(index)
            print(f"Removed task: {removed_task}")
        else:
            print("Invalid task index.")
    
    def save_to_file(self):
        data_to_save = []
        for task in self.tasks:
            data_to_save.append({
                            "id": task.id,
                            "title": task.title,
                            "priority": task.priority,
                            "completed": task.completed
                        })
    
        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(data_to_save, f, indent=4)
        print("saved in - tasks.json!")
    
    def load_from_file(self):
        if not os.path.exists("tasks.json"):
            print("No saved tasks found.")
            return
        
        with open("tasks.json", "r", encoding="utf-8") as f:
            loaded_data = json.load(f)
        
        self.tasks = []
        for item in loaded_data:
            task = Task(item["title"], item["priority"])
            task.id = item.get("id", task.id)
            task.completed = item["completed"]
            self.tasks.append(task)
        print("Loaded tasks from - tasks.json!")

def main():
    manager = TodoManager()
    manager.load_from_file()  # Load existing tasks from JSON

    while True:
        print("\n--- TO-DO LIST MENU ---")
        print("1. Show All Tasks")
        print("2. Add New Task")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Save and Exit")
        
        choice = input("Choose an option (1-5): ")

        if choice == "1":
            manager.show_tasks()
        
        elif choice == "2":
            title = input("Enter task title: ")
            priority = input("Enter priority (High/Medium/Low): ")
            manager.add_task(title, priority)
            manager.save_to_file()
        
        elif choice == "3":
            manager.show_tasks()
            try:
                idx = int(input("Enter task number to mark as completed: "))
                manager.mark_task_completed(idx - 1)
                manager.save_to_file()
            except ValueError:
                print("Error: Please enter a valid number.")
        
        elif choice == "4":
            manager.show_tasks()
            try:
                idx = int(input("Enter task number to delete: "))
                manager.remove_task(idx - 1)
                manager.save_to_file()
            except ValueError:
                print("Error: Please enter a valid number.")
        
        elif choice == "5":
            manager.save_to_file()
            print("Goodbye! Your tasks are saved.")
            break
        
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()

