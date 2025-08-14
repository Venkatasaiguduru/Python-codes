class Node:
    def __init__(self,value):
        self.data=value
        self.link=None
class Linkedlist:
    def __init__(self):
        self.head=None
    def traversal(self):
        if self.head is None:
            print("Linked list is Empty")
            return
        temp = self.head
        while temp:
            print(temp.data,"->",end=" ")
            temp =temp.link
        print("NULL")
    def insert_at_end(self,data):
        new_node= Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.link:
            temp = self.head.link
        temp.link = new_node
    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next = curr.link
            curr.link = prev
            prev = curr
            curr = next
        self.head = next

ob1 = Linkedlist()
ob1.insert_at_end(100)
ob1.insert_at_end(200)
ob1.insert_at_end(300)
ob1.traversal()
ob1.reverse()
ob1.traversal()