class Node:
    def __init__(self,data):
        self.data = data
        self.link = None

class Linkedlist:
    def __init__(self):
         self.head = None
    def traversal(self):
        if self.head is None:
            return
        temp = self.head
        while temp:
            print(temp.data,'->',end=" ")
            temp = temp.link
        print("null")
    
    def insert_end(self,data):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
            return
        last = self.head
        while last.link:
            last = last.link
        last.link = newnode
        
    def rotate_cw(self,k):
        if self.head is None and k == 0:
            return
        length =1
        temp = self.head
        while temp.link:
            temp = temp.link
            length += 1
        tail = temp

        if k%length ==0:
            return
        temp = self.head
        for i in range(length-k-1):
            temp = temp.link

        newhead = temp.link
        temp.link = None
        tail.link = self.head
        self.head = newhead
        return
    
ob = Linkedlist()
ob.insert_end(10)
ob.insert_end(20)
ob.insert_end(30)
ob.insert_end(40)
ob.insert_end(50)
ob.traversal()
ob.rotate_cw(2)
ob.traversal()

