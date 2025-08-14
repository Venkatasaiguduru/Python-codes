class Stack2:
    def __init__(self,max_size):
        self.stack = [None]*max_size
        self.top = -1
        self.max_size = max_size

    def push(self,item):
        if self.top == self.max_size-1:
            print("stack is full")
            return
        else:
            self.top = self.top + 1
            self.stack[self.top]=item
            
    def pop(self):
        if self.top == -1:
            print("sttack is empty")
            return
        else:
            temp = self.stack[self.top]
            self.stack[self.top]=None
            self.top = self.top - 1
            return temp 
    def peek(self):
        if self.top == -1:
            print("stack is empty")
        else:
            return self.stack[self.top]
    def disp(self):
        if self.top == -1:
            print("stack is empty")
            return
        else:
            return self.stack
        
ob = Stack2(5)
ob.push(10)
ob.push(20)
ob.push(30)
ob.push(40)
ob.push(50)
ob.push(60)
print(ob.peek())
print(ob.disp())
print(ob.pop())
print(ob.pop())
print(ob.disp())



# dict={'a':1, 'b':2}
# for i in dict:
#     print(dict[i])
        
        