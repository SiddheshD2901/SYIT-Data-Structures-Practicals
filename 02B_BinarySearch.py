""" Practical 2(b) - Binary Search """

arr = []
n = int(input("Enter number of elements: "))
print("Enter array elements:")
for i in range(n):
    arr.append(int(input()))

target = int(input("Enter number to search: "))
arr.sort()
print("Sorted Array =", arr)

low = 0
high = n - 1
index = -1
while low <= high:
    mid = (low + high) // 2
    if arr[mid] == target:
        index = mid
        break
    elif arr[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

if index == -1:
    print("Element not found using Binary Search")
else:
    print("Element found at index", index, "using Binary Search")
