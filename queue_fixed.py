class Queue:
    def __init__(self,max_size):
        self.queue = [None]*max_size
        self.front =  -1
        self.rear = -1
        self.max_size = max_size
    def enqueue(self,value):
        if self.rear == self.max_size -1:
            print("queue is full ")
            return
        if self.front == -1:
            self.front += 1
        self.rear += 1
        self.queue[self.rear]= value
    def dequeue(self):
        if self.front == -1:
            print("queue is empty")
            return
        ele = self.queue[self.front]
        self.queue[self.front]=None
        if self.front == self.rear:
            self.rear = - 1
            self.front = -1
        else:
            self.front +=1
        return ele
    
    def disp(self):
        print(*self.queue)
        return

    def front_ele(self):
        if not self.front == -1:
            return self.queue[self.front]
        return "empty"
    
    def rear_ele(self):
        if not self.front == -1:
            return self.queue[self.rear]
        return "empty"
    
    # def disp(self):
    #     if self.front == -1:
    #         return "empty"
    #     return self.queue[self.front :self.rear + 1]
    # def isFull(self):
    #     return self.rear + 1 == self.capacity
    # def isEmpty(self):
    #     return self.rear == -1 and self.front == -1
    
q=Queue(5)
for i in [10,20,30,40,50]:
    q.enqueue(i)
print(q.disp())
print(q.front_ele())
print(q.rear_ele())
print(q.dequeue())
print(q.dequeue())
print(q.dequeue())
print(q.dequeue())
print(q.disp())
