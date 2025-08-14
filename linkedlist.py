class Node:
    def __init__(self, value):
        self.data = value
        self.link = None

class Linkedlist:
    def __init__(self):
        self.head = None

    def traversal(self):
        if self.head is None:
            print("Linked list is Empty")
            return
        temp = self.head
        while temp:
            print(temp.data, "->", end=" ")
            temp = temp.link
        print("NULL")
    
    def insert_at_end(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        temp = self.head
        while temp.link:
            temp = temp.link
        temp.link = new_node

    def insert_before_specifiedvalue(self, data, ele):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        if self.head.data == ele:
            new_node.link = self.head
            self.head = new_node
            return
        temp, prev = self.head, None
        while temp and temp.data != ele:
            prev = temp
            temp = temp.link
        if temp is None:
            print("Value not found")
            return
        prev.link = new_node
        new_node.link = temp

    
ob1 = Linkedlist()
# ob1.insert_at_begin(100)
# ob1.insert_at_begin(200)
# ob1.insert_at_begin(300)
ob1.insert_at_end(100)
ob1.insert_at_end(200)
ob1.insert_at_end(300)
ob1.insert_before_specifiedvalue(150, 200)
ob1.traversal()
