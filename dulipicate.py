class Stack2:
    def __init__(self, max_size):
        self.stack = []
        self.max_size = max_size

    def isEmpty(self):
        return len(self.stack) == 0

    def push(self, item):
        if len(self.stack) == self.max_size:
            print("Stack is full")
        else:
            self.stack.append(item)

    def pop(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        else:
            return self.stack.pop()

    def peek(self):
        if self.isEmpty():
            print("Stack is empty")
            return None
        else:
            return self.stack[-1]

    def disp(self):
        if self.isEmpty():
            print("Stack is empty")
            return []
        else:
            return self.stack


ob = Stack2(5)
ob.push(10)
ob.push(20)
ob.push(30)
ob.push(40)
ob.push(50)
ob.push(60)  
print(ob.disp())
print(ob.pop())
print(ob.pop())
print(ob.disp())
