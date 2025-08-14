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
        
    def insert_end(self,data):
        new_node = Node(data)  #creating a node
        if self.head is None:    #inserted node is 1st node
            self.head = new_node    
            return 
        last = self.head
        while last.link:
            last = last.link
        last.link = new_node


    def separate_even_odd(self):
        even = Linkedlist()
        odd = Linkedlist()
        temp = self.head
        while temp :
            if temp.data % 2 ==0:
                even.insert_end(temp.data)
            else:
                odd.insert_end(temp.data)
            temp = temp.link
        return even,odd

ob = Linkedlist()
ob.insert_end(10)
ob.insert_end(20)
ob.insert_end(55)
ob.insert_end(77)
ob.insert_end(100)
# data = int(input())
# while data != -1:
#     ob.insert_end(data)
#     data= int(input())
ob.traversal()
even,odd=ob.separate_even_odd()

even.traversal()
odd.traversal()