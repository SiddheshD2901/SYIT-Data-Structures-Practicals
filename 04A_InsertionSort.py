""" Practical 4(a) - Insertion Sort """

arr = []
n = int(input("Enter the number of elements: "))
print("Enter the elements:")
for i in range(n):
    arr.append(int(input()))

for i in range(1, n):
    key = arr[i]
    j = i - 1
    print("key", key)
    print("i", i)
    print("j", j)
    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j = j - 1
    arr[j + 1] = key

print("Sorted array:")
print(arr)
