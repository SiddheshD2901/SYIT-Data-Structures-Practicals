""" Practical 1(b) - Merge Two Arrays and Sort """

n1 = int(input("Enter number of elements in first array: "))
A = []
print("Enter first array elements:")
for i in range(n1):
    A.append(int(input()))

n2 = int(input("Enter number of elements in second array: "))
B = []
print("Enter second array elements:")
for i in range(n2):
    B.append(int(input()))

while True:
    print("\n--- MERGE ARRAY MENU ---")
    print("1. Merge arrays")
    print("2. Merge and sort arrays")
    print("3. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        C = A + B
        print("Merged array:", C)
    elif choice == 2:
        C = A + B
        C.sort()
        print("Merged array in sorted order:", C)
    elif choice == 3:
        print("Program Ended.")
        break
    else:
        print("Invalid choice!")
