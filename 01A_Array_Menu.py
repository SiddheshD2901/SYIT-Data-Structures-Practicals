""" Practical 1(a) - 1-D Array Searching, Sorting and Reversing """

arr = []
n = int(input("Enter number of elements: "))
for i in range(n):
    arr.append(int(input("Enter element: ")))

while True:
    print("\n--- ARRAY MENU ---")
    print("1. Search")
    print("2. Sort")
    print("3. Reverse")
    print("4. Display")
    print("5. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        key = int(input("Enter element to search: "))
        if key in arr:
            print("Element found at index", arr.index(key))
        else:
            print("Element not found")
    elif choice == 2:
        arr.sort()
        print("Sorted array:", arr)
    elif choice == 3:
        arr.reverse()
        print("Reversed array:", arr)
    elif choice == 4:
        print("Array:", arr)
    elif choice == 5:
        print("Program Ended.")
        break
    else:
        print("Invalid choice!")
