""" Practical 14(c) - Deque """

from collections import deque

dq = deque()
while True:
    print("\n--- DEQUE MENU ---")
    print("1. Insert Front")
    print("2. Insert Rear")
    print("3. Delete Front")
    print("4. Delete Rear")
    print("5. Display")
    print("6. Exit")
    choice = int(input("Enter choice: "))

    if choice == 1:
        element = int(input("Enter element: "))
        dq.appendleft(element)
        print("Element inserted at front.")
    elif choice == 2:
        element = int(input("Enter element: "))
        dq.append(element)
        print("Element inserted at rear.")
    elif choice == 3:
        if len(dq) == 0:
            print("Deque is empty")
        else:
            print("Deleted:", dq.popleft())
    elif choice == 4:
        if len(dq) == 0:
            print("Deque is empty")
        else:
            print("Deleted:", dq.pop())
    elif choice == 5:
        print("Deque:", list(dq))
    elif choice == 6:
        break
    else:
        print("Invalid choice")
