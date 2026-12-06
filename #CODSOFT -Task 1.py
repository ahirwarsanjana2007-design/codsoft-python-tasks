#CODSOFT -Task 1
#CODSOFT - Task 1: To-Do List
#Created by Sanjana

tasks = []

def show_menu():
    print("\n--- TO-DO LIST ---")
    print("1. Add Task")
    print("2. View Task")
    print("3. Update Tasks")
    print("4. Delete Task")
    print("5. Exit")
    
while True:
    show_menu()
    choice = input("Choose option (1-5): ").strip()
    
    if choice == "1":
        task = input("Enter new task: ").strip()
        tasks.append(task)
        print("Task added!")
        
    elif choice == "2":
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            print("\nYour Tasks:")
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
                
    elif choice == "3":
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
        num = int(input("Which task number to update? ").strip()) - 1
        if 0 <= num < len(tasks):
            new_task = input("Enter new task: ").strip()
            tasks[num] = new_task
            print("Task updated!")
        else:
            print("Wrong number!")
            
    elif choice == "4":
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")
        num = int(input("Which task number to delete? ").strip()) - 1
        if 0 <= num < len(tasks):
            tasks.pop(num)
            print("Task deleted!")
        else:
            print("Wrong number!")
            
    elif choice == "5":
        print("Bye! All tasks saved in mind.")
        break
    else:
        print("Please choose 1 to 5 only.")