tasks = []

name = input("Enter your name: ")

def add_task():
    tasks.append(input("Enter a task: "))

def view_tasks():
    if tasks:
        print("Your Tasks:")
        for task in tasks:
            print("-", task)
    else:
        print("No tasks.")

print("Welcome,", name)

while True:
    print("\n1. Add\n2. View\n3. Exit")

    try:
        choice = int(input("Choose: "))

        if choice == 1:
            add_task()
        elif choice == 2:
            view_tasks()
        elif choice == 3:
            print("Goodbye,", name)
            break
        else:
            print("Invalid choice.")

    except ValueError:
        print("Enter a number only.")