from datetime import datetime

# Define tasks list
tasks = [{"title": "Groceries",
 "description": "Shop at Market Basket for food", 
 "due_date": "2024-06-26",
 "completed": True}, {"title": "Groceries",
 "description": "Shop at Market Basket for food", 
 "due_date": "2024-06-26",
 "completed": False}]

# Implement add_task function
def add_task(title, description, due_date):
    tasks.append({"title": title,
        "description":description, 
        "due_date": due_date,
        "completed": False})
    print(f"Task added successfully! \n {tasks} \n")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True
        print(f"Task marked as complete!\n {tasks[index]} \n")
    else:
        print("Invalid task index.")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    for task in tasks:
        if not task.get("completed", False):
            print(f"{task} \n")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    progress = 0
    for task in tasks:
        if task.get("completed", True):
            progress+=1
            print(f"{task} \n")
    return progress