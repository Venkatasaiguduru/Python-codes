class Node:
    def __init__(self, value):
        self.data = value
        self.link = None

class LL:
    def __init__(self):
        self.head = None
    def insert_end(self,data):
        new_node = Node(data)  #creating a node
        if self.head is None:    #inserted node is 1st node
            self.head = new_node    
            return 
        last = self.head
        while last.link:
            last = last.link
        last.link = new_node
    def disp(self):
        if self.head is None :
            print("empty")
            return
        temp = self.head
        while temp:
            print(temp.data,'->',end=" ")
            temp=temp.link
        print("NULL")
    def odd_even(self):
        if self.head==None and self.head.link==None:
            return self.head
        odd =self.head
        even=self.head.link
        evenHead = self.head.link
        while even!=None and even.link!=None:
            odd.link = even.link
            odd =odd.link
            even.link = odd.link
            even=even.link
        odd.link=evenHead
        return self.head
    
ob=LL()
# data = int(input())
# while data != -1:
#     ob.insert_end(data)
#     data= int(input())
ob.insert_end(10)
ob.insert_end(20)
ob.insert_end(55)
ob.insert_end(77)
ob.insert_end(100)
ob.disp()
ob.odd_even()
ob.disp()