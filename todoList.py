print("Welcome to the Todo List Application!");

tasks = []; 
# This is a simple todo list application that allows you to add, view, and delete tasks.
# It uses a list to store tasks and provides a simple text-based menu for interaction.  
def mainMenu():
    options=["1) add tasks","2) view tasks","3) delete task","4) exit"];

    print("\n");
    print("***************");
    print("Main Menu:");
    printString=""
    for o in options:
        printString+=o+"\n";    
    print(printString);
    x = input("Please select an option: ");
    if(x=="1"):
        addTask();
    elif(x=="2"):
        viewTasks();
    elif(x=="3"):
        deleteTask();
    elif(x=="4"):
        print("Exiting the application. Goodbye!");
        exit();
    else:
        print("Invalid option. Please try again.");
        mainMenu();

# Function to add a task to the todo list
# It checks if the task is empty or already exists before adding it.
# If the task is empty, it prompts the user to enter a valid task.
# If the task already exists, it prompts the user to enter a different task.
# After adding a task, it returns to the main menu.
def addTask():
    task = input("Enter the task you want to add: ");
    if(len(task.strip()) == 0):
        print("Task cannot be empty. Please try again.");
        addTask();
        return;
    if task in tasks:
        print("Task already exists. Please enter a different task.");
        addTask();
        return;to
    tasks.append(task);
    print("Task added successfully!");
    mainMenu();

# Function to view all tasks in the todo list
# It checks if there are any tasks available.
# If there are no tasks, it informs the user.
# If there are tasks, it displays them in a numbered list.
# After displaying the tasks, it returns to the main menu.
def viewTasks(backToMainMenu=True):
    if len(tasks)==0:
        print("No tasks available.");
    else:
        print("Current Tasks:");
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}");
    if(backToMainMenu):
        mainMenu();

# Function to delete a task from the todo list
# It checks if there are any tasks available.
def deleteTask():
    if len(tasks)==0:
        print("No tasks available to delete.");
    else:
        viewTasks(backToMainMenu=False);
        try:
            task_number = int(input("Enter the task number you want to delete: "));
        except (ValueError):
            print("Invalid input. Please enter a valid task number.");
            mainMenu();
            return;
    
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1);
            print(f"Task '{removed_task}' deleted successfully!");
        else:
            print("Invalid task number.");
    mainMenu();
mainMenu();
