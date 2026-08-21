tasks = []

while True:

    print("\n=====TO DO LIST=====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")



    choice=input("Choose a Option\n")

    if choice == "1":
        task = input("Enter a new Task\n")
        tasks.append(task)

        print ("Task added Sucessfully")

    elif choice == "2":


        if len(tasks) == 0 :
            print("No task Found")

        else:
            print("\nYour Task")

            for i, task in enumerate(tasks, start=1):
                print (f'{i}.{task}')

    elif choice == '3':
        if len(tasks) == 0 :
            print("No Tasks to Remove")

        else:
            for i, task in enumerate (tasks, start=1):
                 print (f'{i}.{task}')

                 remove_= input("Enter the Task No. You Want to Remove\n:")
        if 1 >= remove_ <= len(tasks):
            removed_ = tasks.pop (remove_ - 1)

            print(f"Removed: {removed_}")

        else:
                print("Invalid task number.")

    elif choice == "4":

        print("Goodbye!")
        break

    else:
        print("Invalid option.")