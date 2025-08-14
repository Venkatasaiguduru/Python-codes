class Node:
    def __init__(self,data):
        self.data = data
        self.link = None

class CircularLL:
    def __init__(self):
        self.head  = None

    def traversal(self):
        if self.head is None:
            print("CLL is empty")
            return
        temp = self.head
        while temp.link != self.head:
            print(temp.data,'->',end=" ")
            temp = temp.link
        print(temp.data)
    def insert_end(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.link = self.head
            return
        last = self.head
        while last.link != self.head:
            last = last.link
        last.link = new_node
        new_node.link = self.head
    def insert_begin(self,data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            new_node.link = self.head
            return
        last = self.head
        while last.link != self.head:
            last = last.link
        last.link = new_node
        new_node.link = self.head
        self.head = new_node
    def delete_begin(self):
        if self.head is None:
            print("CLL is empty")
        if self.head.link == self.head:
            self.head = None
            return
        temp = self.head
        while temp.link != self.head:
            temp = temp.link
        temp.link = self.head.link
        self.head = temp.link
    def delete_end(self):
        if self.head is None:
            print("CLL empty")
        if self.head.link == self.head:
            self.head = None
            return
        temp = self.head 
        while temp.link.link != self.head:
            temp = temp.link
        temp.link =self.head
ob=CircularLL()
data = int(input())
while data != -1:
    # ob.insert_end(data)
    ob.insert_begin(data)
    data = int(input())
ob.traversal()
ob.delete_begin()
ob.delete_end()
ob.traversal()