""" Practical 15(c) - Sort a Doubly Linked List """

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

head = None
n = int(input("Enter number of nodes: "))
for i in range(n):
    data = int(input("Enter element: "))
    new_node = Node(data)
    if head is None:
        head = new_node
    else:
        temp = head
        while temp.next is not None:
            temp = temp.next
        temp.next = new_node
        new_node.prev = temp

print("\nOriginal List:")
temp = head
while temp is not None:
    print(temp.data, end=" <-> ")
    temp = temp.next
print("None")

i = head
while i is not None:
    j = i.next
    while j is not None:
        if i.data > j.data:
            i.data, j.data = j.data, i.data
        j = j.next
    i = i.next

print("\nSorted List:")
temp = head
while temp is not None:
    print(temp.data, end=" <-> ")
    temp = temp.next
print("None")
