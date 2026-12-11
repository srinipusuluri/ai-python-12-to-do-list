tasks = []  # Empty list to store tasks
while True:  # Keep asking for tasks
    task = input("Enter a task (or done): ")  # Read one task
    if task.lower() == "done":  # Check stop word
        break  # Exit the loop
    tasks.append(task)  # Add task to list
print("YOUR TASKS")  # Heading
for number, task in enumerate(tasks, start=1):  # enumerate() adds numbering
    print(number, task)  # Display task number and text
