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

