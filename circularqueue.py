class Queue:
    def __init__(self,capacity):
        self.L = [None]*capacity
        self.front =  -1
        self.rear = -1
        self.capacity = capacity
    def enqueue(self,value):
        if (self.rear + 1)%self.capacity == self.front:
            print("queue is full ")
            return
        if self.front == -1:
            self.front += 1
        self.rear = (self.rear + 1)%self.capacity
        self.L[self.rear]= value
    def dequeue(self):
        if self.front == -1:
            print("queue is empty")
            return
        if self.front == self.rear:
            self.L[self.front] = None
            self.rear = - 1
            self.front = -1
        else:
            self.L[self.front]=None
            self.front = (self.front + 1)%self.capacity

    def disp(self):
        print(*self.L)
    # def isFull(self):
    #     return self.rear + 1 == self.front
    # def isEmpty(self):
    #     return self.front == -1
    
q=Queue(5)
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)
q.enqueue(50)
# for i in [10,20,30,40,50]:
#     q.enqueue(i)
q.disp()
q.dequeue()
q.dequeue()
q.disp()
q.enqueue(60)
q.enqueue(70)
q.enqueue(80)
q.disp()