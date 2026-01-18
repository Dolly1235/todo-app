tasks = []

while True:
    print("\n1.Add Task")
    print("2.View Tasks")
    print("3.Exit")
    
    choice=input("Enter your choice : ")
    
    if choice =="1":
        task = input("Enter task : ")
        tasks.append(task)
        print("Task added!")
        
    elif choice=="2":
        print("Your tasks")
        for i,task in enumerate(tasks,start=1):
            print(i,task)
            
    elif choice =="3":
        print("Bye!")
        break
    
    else:
        print("Invalid input")