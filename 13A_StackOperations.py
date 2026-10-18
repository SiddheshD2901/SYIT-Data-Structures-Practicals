""" Practical 13(a) - Stack Push, Pop, Display and Exit """

stack = []
max = 3
while True:
    print("\n--- STACK MENU ---")
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        if len(stack) == 3:
            print("Stack Overflow")
            continue
        element = int(input("Enter element: "))
        stack.append(element)
        print("Element pushed.")
    elif choice == 2:
        if len(stack) == 0:
            print("Stack Underflow")
        else:
            print("Deleted element:", stack.pop())
    elif choice == 3:
        if len(stack) == 0:
            print("Stack is empty")
        else:
            print("Stack:", stack)
    elif choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice")
