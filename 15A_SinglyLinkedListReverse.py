""" Practical 15(a) - Singly Linked List Reverse Display """

class Node:
    def __init__(self, data):
        self.data = data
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

print("\nLinked List:")
temp = head
while temp is not None:
    print(temp.data, end=" -> ")
    temp = temp.next
print("None")

print("\nReverse Order:")
def reverse_display(node):
    if node is None:
        return
    reverse_display(node.next)
    print(node.data, end=" -> ")

reverse_display(head)
print("None")
