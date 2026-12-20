class Node:
    def __init__(self, data):
        self.data= data
        self.left= None
        self.right= None

class BinarySearchTree:
    def __init__(self):
        self.root= None # root points to the first node of the tree and initially is None

    def insert(self, data):
        new_node= Node(data)
        if self.root is None:
            self.root= new_node
            return
        current= self.root
        while True:
            if data < current.data:
                if current.left is None:
                    current.left= new_node
                    return
                current= current.left
            else:
                if current.right is None:
                    current.right= new_node
                    return
                current= current.right
