tasks = []
print("Welcome to the To-Do List App!")
while True:
    
    print("----To Do List App----")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")
    user_input = input("Please select an option (1-4): ")
    if user_input == "1":
            task = input("Enter the task you want to add: ")
            tasks.append(task)
            print("Task added successfully!")
    elif user_input == "2":
            print("Your tasks are:")
            for i, task in enumerate(tasks):
                print(f"{i+1}. {tasks[i]}")

    elif user_input == "3":
            if len(tasks) == 0:
                   print("No tasks to remove.")
            elif len(tasks) > 0:
                   print("Your tasks are:")
                   for i, task in enumerate(tasks):
                          print(f"{i+1}. {tasks[i]}")
                   task_index = int(input("Enter the number you want to remove: "))
                   if 1 <= task_index <= len(tasks):
                          remove_task = tasks.pop(task_index - 1) # .pop() removes an item from a list and return the removed item
                          print(remove_task, "Removed Successfully!")
    elif user_input == "4":
            print("Thank you for using the To-Do List App!")
            break
    else:
            print("Invalid option! Please select a valid option (1-4).")