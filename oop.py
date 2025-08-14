class Student:           #class creation
    college ="SRU"  #class variable
    year=3
    def getdata(self,name,roll):      #method with parameter
        self.name = name                    #instance variables
        self.roll = roll
    def printdata(self):               #method without parameter
        print("NAME:",self.name)           
        print("ROLL NO:",self.roll)
        

ob1 = Student()       #object creation
ob1.getdata("GVS",54)  #calling method with object
ob1.printdata()

print("college:",Student.college)   #accessing class variables
print("year:",ob1.year)
