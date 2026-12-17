"""Binary search repeatedly halves the search space by comparing the search key with the middle element of the list. This significantly reduces
 the number of comparisons needed to find the target element compared to a linear search.

- Faster than linear search for sorted lists.
- Time complexity: O(log n) in the average and best cases.
"""

class Node:
    def __init__(self, value, left=None, right=None):
        self.value= value
        self.left= left
        self.right= right

class BinarySearchTree:
    def __init__(self):
        self.root= None

    # insertion in binary search tree
    def insert(self, value):
        if self.root is None:
            # create a node with a value and assign it to the root of the tree
            self.root= Node(value)
        else:
            # correct position for the new value is found recursively
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, current, value):
        # pass current node and value to be inserted as arguments
        if value < current.value:
            if current.left is None:
                current.left= Node(value)
            else:
                self._insert_recursive(current.left, value)
        elif value> current.value:
            if current.right is None:
                current.right= Node(value)
            else:
                self._insert_recursive(current.right, value)

    def search(self, target):
        # self..root is the starting point for the search, and target is the value we are looking for
        return self._search_recursive(self.root, target)
    def _search_recursive(self, current, target):
        # current is the current node being examined, and if none, it means the target value is not found in the tree
        if current is None:
            return False
        if target== current.value:
            return True
        if target < current.value:
            return self._search_recursive(current.left, target)
        else:
            return self._search_recursive(current.right, target)
        

if __name__== "__main__":
    bst= BinarySearchTree()
    bst.insert(50)
    bst.insert(30)
    bst.insert(70)
    bst.insert(20)
    bst.insert(40)
    bst.insert(60)
    bst.insert(80)

    # search for a value in the binary search tree
    target= 60
    if bst.search(target):
        print(f"{target} found in the binary search tree.")
    else:
        print(f"{target} not found in the binary search tree.")