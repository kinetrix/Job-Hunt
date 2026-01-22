class Stack:
    def __init__(self):
        self.stack = []

    def push(self, value):
        self.stack.append(value)

    def pop(self):
        if len(self.stack) == 0:
            print("Stack Underflow")
            return None
        return self.stack.pop()

    def peek(self):
        if len(self.stack) == 0:
            print("Stack is empty")
            return None
        return self.stack[-1]

    def is_empty(self):
        return len(self.stack) == 0

    def size(self):
        return len(self.stack)


'''
Pseudo Code:
CreateStack():
    stack = empty list

Push(stack, value):
    add value to stack

Pop(stack):
    if stack is empty:
        print "Stack Underflow"
        return
    remove and return top element

Peek(stack):
    if stack is empty:
        print "Stack is empty"
        return
    return top element

IsEmpty(stack):
    return (size of stack == 0)

Size(stack):
    return number of elements in stack
'''



#Stack using Array
class ArrayStack:
    def __init__(self, capacity):
        self.capacity = capacity
        self.stack = [None] * capacity
        self.top = -1

    def is_empty(self):
        return self.top == -1

    def is_full(self):
        return self.top == self.capacity - 1

    def push(self, value):
        if self.is_full():
            print("Stack Overflow")
            return

        self.top += 1
        self.stack[self.top] = value

    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return None

        removed = self.stack[self.top]
        self.top -= 1
        return removed

    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.stack[self.top]

    def size(self):
        return self.top + 1


'''
Pseudo Code:
CreateStack(capacity):
    stack = array of size capacity
    top = -1

IsEmpty():
    return (top == -1)

IsFull():
    return (top == capacity - 1)

Push(value):
    if IsFull():
        print "Stack Overflow"
        return
    top = top + 1
    stack[top] = value

Pop():
    if IsEmpty():
        print "Stack Underflow"
        return
    removed = stack[top]
    top = top - 1
    return removed

Peek():
    if IsEmpty():
        print "Stack is empty"
        return
    return stack[top]

Size():
    return top + 1
'''




#Stack using Linked List
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListStack:
    def __init__(self):
        self.top = None

    def is_empty(self):
        return self.top is None

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.is_empty():
            print("Stack Underflow")
            return None

        removed = self.top.data
        self.top = self.top.next
        return removed

    def peek(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        return self.top.data

    def size(self):
        count = 0
        temp = self.top
        while temp:
            count += 1
            temp = temp.next
        return count


'''
Pseudo Code:
CreateStack():
    top = null

IsEmpty():
    return (top == null)

Push(value):
    newNode = create node with data = value
    newNode.next = top
    top = newNode

Pop():
    if IsEmpty():
        print "Stack Underflow"
        return
    removed = top.data
    top = top.next
    return removed

Peek():
    if IsEmpty():
        print "Stack is empty"
        return
    return top.data

Size():
    count = 0
    temp = top
    while temp != null:
        count = count + 1
        temp = temp.next
    return count
'''