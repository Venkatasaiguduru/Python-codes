class Node:
    def __init__(self,value):
        self.value = value
        self.next = None
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None
    def enqueue(self,value):
        newnode = Node(value)
        if self.front is None:
            self.front = newnode
            self.rear = newnode
            return
        self.rear.next = newnode
        self.rear = newnode
    def dequeue(self):
        if self.front is None:
            print("queue is empty")
            return
        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
        
    def disp(self):
        if self.front is None:
            print("queue is empty")
            return
        temp = self.front
        while temp!= None:
            print(temp.value,'->',end=" ")
            temp = temp.next
        print("null")

q=Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)

# for i in [10,20,30,40,50]:
#     q.enqueue(i)
q.disp()
q.dequeue()
q.dequeue()
q.disp()


        