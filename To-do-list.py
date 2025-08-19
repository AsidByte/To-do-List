
tasks = []

while True:
    print("\nYour tasks:", tasks)
    print("a) Add task")
    print("e) Exit")

    choice = input("Enter choice: ").strip().lower()

    if choice == "a":
        task = input("Enter task: ").strip()
        tasks.append(task)
        print("Task added!")

    elif choice == "e":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")
