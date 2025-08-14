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
    def insert_begin(self,data):
        new_node = Node(data)  #creating a node
        if self.head is None:    #inserted node is 1st node
            self.head = new_node    
            return 
        new_node.link = self.head    # other than 1st node
        self.head = new_node
    def insert_end(self,data):
        new_node= Node(data)
        if self.head is None:
            self.head = new_node
            return 
        temp = self.head
        while temp.link:
            temp = temp.link
        temp.link= new_node
    def insert_specific(self,data,ele):
        new_node= Node(data)
        if self.head is None:
            self.head = new_node
            return
        if self.head.data == ele:
            new_node.link = self.head
            self.head = new_node
            return
        temp,prev = self.head,None
        while temp and temp != ele:
            prev = temp
            temp = temp.link
        if temp is None:
            print("Value not found")
            return
        prev.link = new_node
        new_node.link = temp
    def delete_end(self):
        if self.head == None:
            return "EMPTY LIST"
        if self.head.link == None:
            self.head = None
        temp = self.head
        while temp.link :
            prev = temp 
            temp = temp.link
        prev.link = None
    def delete_begin(self):
        if self.head == None:
            return "EMPTY LIST"
        if self.head.link == None:
            self.head = None
        # temp = self.head
        self.head = self.head.link


ob=Linkedlist()
ob.insert_begin(200)
ob.insert_begin(100)
ob.insert_end(300)
ob.insert_end(400)
ob.insert_end(500)
ob.insert_specific(250,300)
# ob.delete_end()
ob.delete_begin()
ob.traversal()

