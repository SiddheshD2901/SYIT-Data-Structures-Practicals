""" Practical 5(a) - Create a Tree and Display Elements """

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.children = []

root = TreeNode("A")
child1 = TreeNode("B")
child2 = TreeNode("C")
child3 = TreeNode("D")

root.children.append(child1)
root.children.append(child2)
child1.children.append(child3)

def display(node):
    print(node.data)
    for child in node.children:
        display(child)

print("Tree Elements:")
display(root)
