""" Practical 14(b) - Circular Queue """

size = int(input("Enter queue size: "))
queue = [None] * size
front = -1
rear = -1

while True:
    print("\n--- CIRCULAR QUEUE ---")
    print("1. Insert")
    print("2. Delete")
    print("3. Display")
    print("4. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        if (rear + 1) % size == front:
            print("Circular Queue is full")
        else:
            element = int(input("Enter element: "))
            if front == -1:
                front = 0
                rear = 0
            else:
                rear = (rear + 1) % size
            queue[rear] = element
            print("Element inserted.")
    elif choice == 2:
        if front == -1:
            print("Circular Queue is empty")
        else:
            print("Deleted element:", queue[front])
            queue[front] = None
            if front == rear:
                front = -1
                rear = -1
            else:
                front = (front + 1) % size
    elif choice == 3:
        if front == -1:
            print("Circular Queue is empty")
        else:
            print(queue)
    elif choice == 4:
        break
    else:
        print("Invalid choice")
