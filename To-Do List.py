tasks = []
choice = 0

while choice != 4:

    print("\n===== TO-DO LIST =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        new_task = input("Enter the task: ")
        tasks.append(new_task)
        print("Task added successfully!")

    elif choice == 2:
        if len(tasks) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == 3:
        if len(tasks) == 0:
            print("No tasks to delete.")
        else:
            print("\nYour Tasks:")
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

            task_number = int(input("Enter the task number to delete: "))

            if 1 <= task_number <= len(tasks):
                tasks.pop(task_number - 1)
                print("Task deleted successfully!")
            else:
                print("Invalid task number.")

    elif choice == 4:
        print("Thank you for using the To-Do List!")

    else:
        print("Invalid choice. Please try again.")
