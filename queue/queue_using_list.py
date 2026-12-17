class Queue:
    def __init__(self):
        self.items=[]
    def is_empty(self):
        return len(self.items) == 0
        
    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        # removing from the front of queue
        if self.is_empty():
            raise IndexError("dequeue from an empty array")
        # pop(0) removes and returns the first item in the list, which is the front of the queue
        return self.items.pop(0)

    # peek method returns the front item of the queue without removing it. If the queue is empty, it returns None.
    def peek(self):
        if self.is_empty():
            return None
        return self.items[0]

if __name__== "__main__":
    queue= Queue()
    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    print(queue.dequeue())  # Output: 10
    print(queue.peek())     # Output: 20
    print(queue.dequeue())  # Output: 20
    print(queue.is_empty()) # Output: False
    print(queue.dequeue())  # Output: 30
    print(queue.is_empty()) # Output: True