class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.capacity == self.front

    def enqueue(self, value):
        if self.is_full():
            print("Queue Overflow")
            return

        if self.is_empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.capacity
        self.queue[self.rear] = value

    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow")
            return None

        removed = self.queue[self.front]

        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.capacity

        return removed

    def front_element(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        return self.queue[self.front]

    def size(self):
        if self.is_empty():
            return 0
        return (self.rear - self.front + self.capacity) % self.capacity + 1


'''
Pseudo Code:
CreateCircularQueue(capacity):
    queue = array of size capacity
    front = -1
    rear = -1

IsEmpty():
    return (front == -1)

IsFull():
    return ((rear + 1) mod capacity == front)

Enqueue(value):
    if IsFull():
        print "Queue Overflow"
        return
    if IsEmpty():
        front = 0
    rear = (rear + 1) mod capacity
    queue[rear] = value

Dequeue():
    if IsEmpty():
        print "Queue Underflow"
        return
    removed = queue[front]
    if front == rear:
        front = -1
        rear = -1
    else:
        front = (front + 1) mod capacity
    return removed

Front():
    if IsEmpty():
        print "Queue is empty"
        return
    return queue[front]

Size():
    if IsEmpty():
        return 0
    return (rear - front + capacity) mod capacity + 1
'''