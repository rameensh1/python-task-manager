
import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    return []

def save_tasks():
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

tasks = load_tasks()

def add_task():
    task = input("Enter your task: ")

    tasks.append({
        "title": task,
        "completed": False
    })

    save_tasks()
    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available!")
        return

    for index, task in enumerate(tasks, start=1):
        status = "Completed" if task["completed"] else "Pending"
        print(f"{index}. {task['title']} - {status}")

def complete_task():
    view_tasks()

    if not tasks:
        return

    number = int(input("Enter task number: "))

    if 1 <= number <= len(tasks):
        tasks[number - 1]["completed"] = True
        save_tasks()
        print("Task completed!")

def delete_task():
    view_tasks()

    if not tasks:
        return

    number = int(input("Enter task number: "))

    if 1 <= number <= len(tasks):
        tasks.pop(number - 1)
        save_tasks()
        print("Task deleted!")

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        complete_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")
