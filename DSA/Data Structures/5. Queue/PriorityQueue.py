class PriorityQueue:
    def __init__(self):
        self.pq = []

    def is_empty(self):
        return len(self.pq) == 0

    def insert(self, value):
        self.pq.append(value)

    def delete_max(self):
        if self.is_empty():
            print("Priority Queue Underflow")
            return None

        max_index = 0
        for i in range(1, len(self.pq)):
            if self.pq[i] > self.pq[max_index]:
                max_index = i

        return self.pq.pop(max_index)

    def peek(self):
        if self.is_empty():
            print("Priority Queue is empty")
            return None

        max_index = 0
        for i in range(1, len(self.pq)):
            if self.pq[i] > self.pq[max_index]:
                max_index = i

        return self.pq[max_index]

    def size(self):
        return len(self.pq)


'''
Pseudo Code:
CreatePriorityQueue():
    pq = empty list

IsEmpty():
    return (size of pq == 0)

Insert(pq, value):
    add value to pq

DeleteMax(pq):
    if pq is empty:
        print "Priority Queue Underflow"
        return

    max_index = 0
    for i from 1 to size(pq) - 1:
        if pq[i] > pq[max_index]:
            max_index = i

    remove and return pq[max_index]

Peek(pq):
    if pq is empty:
        print "Priority Queue is empty"
        return

    max_index = 0
    for i from 1 to size(pq) - 1:
        if pq[i] > pq[max_index]:
            max_index = i

    return pq[max_index]

Size(pq):
    return number of elements in pq
'''