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

    def insert_end(self, data):
        new_node = Node(data)  # Creating a new node
        if self.head is None:  # If list is empty
            self.head = new_node
            return
        last = self.head
        while last.link:
            last = last.link
        last.link = new_node

    # def separate_even_odd(self):
    #     even = Linkedlist()
    #     odd = Linkedlist()
    #     temp = self.head
    #     while temp:
    #         if temp.data % 2 == 0:
    #             even.insert_end(temp.data)
    #         else:
    #             odd.insert_end(temp.data)
    #         temp = temp.link  # Move to next node
    #     return even, odd

# Example Usage
ob = Linkedlist()
ob.insert_end(10)
ob.insert_end(20)
ob.insert_end(55)
ob.insert_end(77)
ob.insert_end(100)

# Separate even and odd
even, odd = ob.separate_even_odd()

print("Original Linked List:")
ob.traversal()

# print("\nEven Linked List:")
# even.traversal()

# print("\nOdd Linked List:")
# odd.traversal()
