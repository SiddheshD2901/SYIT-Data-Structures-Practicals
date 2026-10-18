""" Practical 14(a) - Queue Insert, Delete, Display and Exit """

queue = []
while True:
    print("\n--- QUEUE MENU ---")
    print("1. Insert")
    print("2. Delete")
    print("3. Display")
    print("4. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        element = int(input("Enter element: "))
        queue.append(element)
        print("Element inserted.")
    elif choice == 2:
        if len(queue) == 0:
            print("Queue Underflow")
        else:
            print("Deleted element:", queue.pop(0))
    elif choice == 3:
        if len(queue) == 0:
            print("Queue is empty")
        else:
            print("Queue:", queue)
    elif choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice")
