class Stack1:
    def __init__(self):
        self.stack = []
    def isEmpty(self):
        return len(self.stack)==0
    def push(self,item):
        self.stack.append(item)
        # if len(self.stack) < 5:
        #     self.stack.append(item)
        # else:
        #     print("stack is full")
        
    def pop(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            temp = self.stack.pop()
            return temp
    def peek(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            return self.stack[-1]
    def disp(self):
        if self.isEmpty():
            print("stack is empty")
        else:
            return self.stack
        
ob = Stack1()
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