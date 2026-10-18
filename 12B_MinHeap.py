""" Practical 12(b) - Insert into Minimum Heap """

def insert_min(heap, value):
    heap.append(value)
    i = len(heap) - 1
    while i > 0:
        parent = (i - 1) // 2
        if heap[parent] > heap[i]:
            heap[parent], heap[i] = heap[i], heap[parent]
            i = parent
        else:
            break

heap = []
elements = [40, 20, 30, 10, 50]
for x in elements:
    insert_min(heap, x)
print("Minimum Heap")
print(heap)
