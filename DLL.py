class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
        self.prev = None
class DLL:
    def __init__(self):
        self.head = None
    
    def traversal(self):
        if self.head == None:
            print("DLL is empty")
            return
        temp = self.head
        while temp != None:
            print(temp.data,'->',end=" ")
            temp=temp.next
        print("Null")
    
    def insert_end(self,data):
        newnode=Node(data)
        if self.head == None:
            self.head = newnode
            return
        temp = self.head
        while temp.next != None:
            temp=temp.next
        temp.next = newnode
        newnode.prev = temp
    def insert_begin(self,data):
        newnode = Node(data)
        if self.head == None:
            self.head = newnode
            return
        newnode.next = self.head
        self.head.prev = newnode
        self.head = newnode
    def insert_before_specifiedvalue(self, data, ele):
        newnode = Node(data)
        if self.head is None:
            self.head = newnode
            return
        if self.head.data == ele:
            newnode.next = self.head
            self.head.prev = newnode
            self.head = newnode
            return
        temp, prev = self.head, None
        while temp and temp.data != ele:
            prev = temp
            temp = temp.next
        if temp is None:
            print("Value not found")
            return
        prev.next = newnode
        newnode.next = temp
        temp.prev = newnode
        newnode.prev = prev

    def delete_begin(self):
        if self.head == None:
            print("DLL is empty")
            return
        self.head =self.head.next
        self.head.prev = None
    def delete_end(self):
        if self.head == None:
            print("DLL is empty")
            return
        if self.head.next == None:
            self.head = None
            return
        temp = self.head
        while temp.next :
            prev = temp
            temp = temp.next
        prev.next = None

ob = DLL()
ob.insert_end(11)
ob.insert_end(33)
ob.insert_begin(22)
ob.insert_before_specifiedvalue(15,11)
ob.delete_begin()
ob.delete_end()
ob.traversal()