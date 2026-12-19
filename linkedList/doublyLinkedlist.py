
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None  # Points to the previous node
        self.next = None  # Points to the next node


# Create Doubly Linked List class
class DoublyLinkedList:
    def __init__(self):
        self.head = None  # Points to the first node
        self.tail = None  # Points to the last node

    # 1. Insertion at the beginning
    def insert_at_beginning(self, data):
        new_node = Node(data)

        if self.head is None:
            # If the list is empty, new node is both head and tail
            self.head = new_node
            self.tail = new_node

        else:
            # Connect the new node to the current head
            new_node.next = self.head

            # Connect the old head backward to the new node
            # The old head is no longer the first node
            self.head.prev = new_node

            # Update head to point to the new first node
            self.head = new_node

    # 2. Insertion at the end
    def insert_at_end(self, data):
        new_node = Node(data)

        if self.head is None:
            # If empty, new node becomes both head and tail
            self.head = new_node
            self.tail = new_node

        else:
            # New node points backward to the current last node
            new_node.prev = self.tail

            # Old tail points forward to the new node
            self.tail.next = new_node

            # Update tail to the new last node
            self.tail = new_node

    # 3. Insert after a specific value
    def insert_after(self, target, data):
        current = self.head

        # Traverse the list to find the target node
        while current is not None:

            if current.data == target:
                new_node = Node(data)

                # New node points backward to current node
                new_node.prev = current

                # New node points forward to the next node
                new_node.next = current.next

                if current.next is not None:
                    # The next node points backward to new_node
                    current.next.prev = new_node

                else:
                    # If current was the last node, update tail
                    self.tail = new_node

                # Current node points forward to new_node
                current.next = new_node

                return  # Stop after successful insertion

            # Move to the next node if target is not found
            current = current.next

    # 4. Display the list from beginning to end
    def traverse_forward(self):
        current = self.head

        while current is not None:
            print(current.data, end=" <-> ")
            current = current.next

        print("None")

    # 5. Display the list from end to beginning
    def traverse_backward(self):
        current = self.tail

        while current is not None:
            print(current.data, end=" <-> ")
            current = current.prev

        print("None")


# ---------------- MAIN BLOCK ----------------

if __name__ == "__main__":

    # Create a doubly linked list
    dll = DoublyLinkedList()

    # Insert at the end
    dll.insert_at_end(10)
    dll.insert_at_end(20)
    dll.insert_at_end(30)

    print("Original List:")
    dll.traverse_forward()

    # Insert at the beginning
    dll.insert_at_beginning(5)

    print("\nAfter inserting 5 at beginning:")
    dll.traverse_forward()

    # Insert after a specific value
    dll.insert_after(20, 25)

    print("\nAfter inserting 25 after 20:")
    dll.traverse_forward()

    # Traverse backward
    print("\nBackward Traversal:")
    dll.traverse_backward()
