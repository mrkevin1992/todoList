print("Welcome to the Todo List Application!");

tasks = []; 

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

def viewTasks(backToMainMenu=True):
    if len(tasks)==0:
        print("No tasks available.");
    else:
        print("Current Tasks:");
        for i, task in enumerate(tasks, start=1):
            print(f"{i}. {task}");
    if(backToMainMenu):
        mainMenu();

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
