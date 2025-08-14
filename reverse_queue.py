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
    
    # def reverse(self):
    #     stack = []
    #     if self.front == self.rear == -1:
    #         return "empty"
    #     while self.front != -1:
    #         element = self.dequeue()
    #         stack.append(element)
    #     while stack:
    #         element = stack.pop()
    #         self.enqueue(element)
    #     return
    
    def reverse(self):
        stack = []
        if self.front == self.rear == -1:
            return "empty"
        while self.front != -1:
            stack.append(self.dequeue())
        while stack:
            self.enqueue(stack.pop())
        
    
    def disp(self):
        print(*self.queue)
        

q=Queue(5)
for i in [10,20,30,40,50]:
    q.enqueue(i)
print(q.disp())
q.reverse()
print(q.disp())
