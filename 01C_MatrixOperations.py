""" Practical 1(c) - Matrix Addition, Multiplication and Transpose """

r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))

print("Enter First Matrix:")
A = []
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    A.append(row)

print("Enter Second Matrix:")
B = []
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    B.append(row)

while True:
    print("\n----- MATRIX MENU -----")
    print("1. Matrix Addition")
    print("2. Matrix Multiplication")
    print("3. Transpose of First Matrix")
    print("4. Exit")
    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Addition of Matrices:")
        for i in range(r):
            for j in range(c):
                print(A[i][j] + B[i][j], end=" ")
            print()
    elif choice == 2:
        if r != c:
            print("For this program, matrices must be square.")
        else:
            result = []
            for i in range(r):
                row = []
                for j in range(c):
                    total = 0
                    for k in range(c):
                        total += A[i][k] * B[k][j]
                    row.append(total)
                result.append(row)
            print("Multiplication of Matrices:")
            for row in result:
                print(row)
    elif choice == 3:
        print("Transpose of First Matrix:")
        for i in range(c):
            for j in range(r):
                print(A[j][i], end=" ")
            print()
    elif choice == 4:
        print("Program Ended.")
        break
    else:
        print("Invalid Choice!")
