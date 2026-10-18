""" Practical 11 - Linear Probing """

size = 10
hash_table = [-1] * size

def insert(value):
    index = value % size
    while hash_table[index] != -1:
        index = (index + 1) % size
    hash_table[index] = value

numbers = [25, 35, 15, 45]
for num in numbers:
    insert(num)

print("Hash Table")
for i in range(size):
    print(i, ":", hash_table[i])
