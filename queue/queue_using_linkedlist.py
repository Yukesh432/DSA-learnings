class QueueNode:
    def __init__(self,value):
        self.value= value
        self.next= None


class LinkedQueue:
    def __init__(self):
        self.front= None
        self.rear= None
        self._size=0

    def is_empty(self):
        return self.front is None # returns True if the front of the queue is None, indicating that the queue is empty
    def enqueue(self, value):
        new_node= QueueNode(value)
        if self.rear is None:
            # queue was empty, both front and rear point to the new node
            self.front= self.rear= new_node
        else:
            # add the new node at the end of the queue
            self.rear.next= new_node
            # update the rear pointer to point to the new node
            self.rear= new_node
        self._size += 1 # increment the size of the queue

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        removed_value= self.front.value
        self.front= self.front.next
        if self.front is None:
            # queue is empty after dequeue, set rear to None as well
            self.rear= None
        self._size -= 1 # decrement the size of the queue
        return removed_value

    def peek(self):
        if self.is_empty():
            return None
        return self.front.value

    def size(self):
        return self._size

if __name__== "__main__":
    queue= LinkedQueue()
    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    print(queue.dequeue())  # Output: 10
    print(queue.peek())     # Output: 20
    print(queue.dequeue())  # Output: 20
    print(queue.is_empty()) # Output: False
    print(queue.dequeue())  # Output: 30
    print(queue.is_empty()) # Output: True