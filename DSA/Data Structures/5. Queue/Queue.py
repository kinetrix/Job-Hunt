class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, value):
        self.queue.append(value)

    def dequeue(self):
        if len(self.queue) == 0:
            print("Queue Underflow")
            return None
        return self.queue.pop(0)

    def front(self):
        if len(self.queue) == 0:
            print("Queue is empty")
            return None
        return self.queue[0]

    def is_empty(self):
        return len(self.queue) == 0

    def size(self):
        return len(self.queue)


'''
Pseudo Code:
CreateQueue():
    queue = empty list

Enqueue(queue, value):
    add value to end of queue

Dequeue(queue):
    if queue is empty:
        print "Queue Underflow"
        return
    remove and return front element

Front(queue):
    if queue is empty:
        print "Queue is empty"
        return
    return front element

IsEmpty(queue):
    return (size of queue == 0)

Size(queue):
    return number of elements in queue
'''




#Queue using Array
class ArrayQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = -1
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

    def enqueue(self, value):
        if self.is_full():
            print("Queue Overflow")
            return

        self.rear += 1
        self.queue[self.rear] = value
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow")
            return None

        removed = self.queue[self.front]
        self.front += 1
        self.size -= 1
        return removed

    def front_element(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        return self.queue[self.front]

    def get_size(self):
        return self.size


'''
Pseudo Code:
CreateQueue(capacity):
    queue = array of size capacity
    front = 0
    rear = -1
    size = 0

IsEmpty():
    return (size == 0)

IsFull():
    return (size == capacity)

Enqueue(value):
    if IsFull():
        print "Queue Overflow"
        return
    rear = rear + 1
    queue[rear] = value
    size = size + 1

Dequeue():
    if IsEmpty():
        print "Queue Underflow"
        return
    removed = queue[front]
    front = front + 1
    size = size - 1
    return removed

Front():
    if IsEmpty():
        print "Queue is empty"
        return
    return queue[front]

Size():
    return size
'''



#Queue using Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    def enqueue(self, value):
        new_node = Node(value)

        if self.is_empty():
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

    def dequeue(self):
        if self.is_empty():
            print("Queue Underflow")
            return None

        removed = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return removed

    def front_element(self):
        if self.is_empty():
            print("Queue is empty")
            return None
        return self.front.data

    def size(self):
        count = 0
        temp = self.front
        while temp:
            count += 1
            temp = temp.next
        return count


'''
Pseudo Code:
CreateQueue():
    front = null
    rear = null

IsEmpty():
    return (front == null)

Enqueue(value):
    newNode = create node with data = value
    newNode.next = null

    if IsEmpty():
        front = newNode
        rear = newNode
    else:
        rear.next = newNode
        rear = newNode

Dequeue():
    if IsEmpty():
        print "Queue Underflow"
        return

    removed = front.data
    front = front.next

    if front == null:
        rear = null

    return removed

Front():
    if IsEmpty():
        print "Queue is empty"
        return
    return front.data

Size():
    count = 0
    temp = front
    while temp != null:
        count = count + 1
        temp = temp.next
    return count
'''