# ===== DAILY TASK MANAGER =====

task_dic = {}

while True:

    # UI / Menu
    print('''
 ===== DAILY TASK MANAGER =====
 1. Add task
 2. View tasks
 3. Mark task as completed
 4. Delete task
 5. Exit
 ''')

    user_choice = int(input("Enter your choice: "))

    # Add task
    if user_choice == 1:
        print("============ Add Task ============")

        task = input("Enter task: ").strip()

        task_dic[task] = "Pending"

        print("Task added successfully!")

        input("\nPress Enter to return to menu...")

    # View tasks
    elif user_choice == 2:
        print("============ Your Tasks ============")

        if len(task_dic) == 0:
            print("No tasks found.")
        else:
            for number, task in enumerate(task_dic, start=1):
                print(f"{number}. {task} [{task_dic[task]}]")

        input("\nPress Enter to return to menu...")

    # Mark completed
    elif user_choice == 3:
        print("================ Mark As Completed ==============")
        while True:
            mark_task = input("Enter task or press e to exit : ").strip()
            if mark_task == "e":
                break
            task_dic[mark_task] = "Completed"
            print("Task marked successfully!")

    # Delete task
    elif user_choice == 4:
        print("============ Delete Task ============")
        while True:
            delete_task = input("Enter task or press e to exit : ").strip()
            if delete_task == "e":
                break
            task_dic.pop(delete_task)
            print("Task deleted successfully!")
    # Exit
    elif user_choice == 5:
        print("Goodbye!")
        break

    # Invalid choice
    else:
        print("Invalid choice!")

        input("\nPress Enter to return to menu...")