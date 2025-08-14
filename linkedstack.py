class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Stack1:
    def __init__(self):
        self.top = None

    def push(self, data):
        newnode = Node(data)
        newnode.next = self.top
        self.top = newnode

    def pop(self):
        if self.is_empty():
            print("Stack is empty")
            return None
        temp = self.top.data
        self.top = self.top.next
        return temp

    def is_empty(self):
        return self.top is None

    def disp(self):
        if self.is_empty():
            print("Stack is empty")
        else:
            temp = self.top
        while temp:
            print(temp.data,"->",end=" ")
            temp =temp.next
        print("NULL")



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
