class Canteen:
    def __init__(self,chai,puff):
        self.chai = chai
        self.puff = puff
    def readdata(self,pizza,burger):
        self.pizza = pizza
        self.burger = burger
    def display(self):
        print("chai:",self.chai)
        print(self.puff)
        print(self.pizza)
        print(self.burger)
    def __del__(self):
        print("Delete everything")

c1=Canteen(10,20)
c1.readdata(100,50)
c1.display()
