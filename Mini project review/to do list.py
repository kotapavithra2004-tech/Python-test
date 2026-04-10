tasks = []

while True:
    print("\n1.Add  2.Remove  3.Show  4.Exit")
    choice = input("Enter choice: ")

    if choice == '1':
        task = input("Enter task: ")
        tasks.append(task)

    elif choice == '2':
        task = input("Enter task to remove: ")
        if task in tasks:
            tasks.remove(task)
        else:
            print("Not found")

    elif choice == '3':
        print("Tasks:", tasks)

    elif choice == '4':
        break