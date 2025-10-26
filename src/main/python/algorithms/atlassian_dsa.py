
"""
Input:
file1.txt (size: 100)
file2.txt (size: 200) in collection "collection1"
file3.txt (size: 200) in collection "collection1"
file4.txt (size: 300) in collection "collection2"
file5.txt (size: 10)

For this system we would like to generate a report that lists:
The total size of all files stored; and
The top N collections (by file size) where N can be a user-defined value

{
    "file1" : [100, collection_1]
    "file2" : 200,

}

"""


def total_file_size(file_details):
    total = 0
    for file_detail in file_details:
        total = total + file_detail[1]
    return total


def top_k_collections(file_details, k):
    collection_freq = {}
    for file_detail in file_details:
        collection = file_detail[2] or "None"
        collection_freq[collection] = collection_freq.get(collection, 0) + file_detail[1]

    heap = Heap()
    for collection in collection_freq:
        heap.heappush(Node(collection, collection_freq[collection]))

    top_k_collections = []
    for i in range(k):
        top_k_collections.append(heap.pop().collection)

    return top_k_collections


class Node:
    def __init__(self, collection, frequency):
        self.collection = collection
        self.frequency = frequency


class Heap:
    #Max Heap
    """
                1
        4               5
    2      3        0

    5 4 1 2 3  6

    Children(i): 2i+1, 2i+2
    Parent(i): int((i-1)/2)
    """
    def __init__(self):
        self.arr = []

    def get_parent(self, i):
        return int((i-1)/2)

    def get_children(self, i):
        return (2*i)+1, (2*i)+2

    def get_largest_idx(self, idx):
        children = self.get_children(idx)
        if children[0] < len(self.arr):
            child_0_val = self.arr[children[0]].frequency
        else:
            child_0_val = float("-inf")
        if children[1] < len(self.arr):
            child_1_val = self.arr[children[1]].frequency
        else:
            child_1_val = float("-inf")
        if child_0_val > child_1_val and child_0_val > self.arr[idx].frequency:
            return children[0]
        elif child_1_val > child_0_val and child_1_val > self.arr[idx].frequency:
            return children[1]
        else:
            return idx

    def pop(self):
        head = self.arr[0]
        last_idx = len(self.arr) - 1
        self.arr[0] = self.arr[last_idx]
        self.arr = self.arr[0: last_idx]

        curr_idx = 0
        largest_among_children = self.get_largest_idx(curr_idx)
        while curr_idx!= largest_among_children:
            # <swap curr_idx and largest_among_children>
            temp = self.arr[curr_idx]
            self.arr[curr_idx] = self.arr[largest_among_children]
            self.arr[largest_among_children] = temp
            curr_idx = largest_among_children
            largest_among_children = self.get_largest_idx(curr_idx)

        return head


    def heappush(self, node: Node):
        self.arr.append(node)
        inserted_idx = len(self.arr)-1
        par = self.get_parent(inserted_idx)
        while inserted_idx>0 and self.arr[par].frequency < self.arr[inserted_idx].frequency:
            temp = self.arr[par]
            self.arr[par] = self.arr[inserted_idx]
            self.arr[inserted_idx] = temp
            inserted_idx = par
            par = self.get_parent(inserted_idx)


if __name__ == '__main__':
    input = [
        ["file1.txt", 100, "None"],
        ["file2.txt", 200, "collection1"],
        ["file3.txt", 200, "collection1"],
        ["file4.txt", 300, "collection2"],
        ["file5.txt", 10, "None"]
    ]
    assert total_file_size(input) == 810
    assert top_k_collections(input, 2) == ["collection1", "collection2"]
