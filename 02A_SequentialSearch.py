""" Practical 2(a) - Sequential Search """

arr = []
n = int(input("Enter number of elements: "))
print("Enter array elements:")
for i in range(n):
    arr.append(int(input()))

target = int(input("Enter number to search: "))
index = -1
for i in range(n):
    if arr[i] == target:
        index = i
        break

if index == -1:
    print("Element not found using Sequential Search")
else:
    print("Element found at index", index, "using Sequential Search")
