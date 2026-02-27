tasks = []
def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added!")

def view_tasks():
    if not tasks:
        print("No tasks yet!")    
    else:
        for i, task in enumerate(tasks):
            print(f"{i+1}.{task}")

def remove_task():
    view_tasks()
    num = int(input("Enter task number to remove: "))
    if 1 <= num <= len(tasks):
        removed = tasks.pop(num-1)
        print(f"Removed task: {removed}")
    else:
        print("Invalid task number!")

while True:
    print("\n1. Add Task\n2. View Tasks\n3. Remove Task\n4. Exit")
    choice = input("Enter Choice: ")

    if choice == '1':
        add_task()
    elif choice == '2':
        view_tasks()
    elif choice == '3':
        remove_task()
    elif choice == '4':
        print("Good Bye!")
        break
    else:
        print("Invalid Choice")                                        