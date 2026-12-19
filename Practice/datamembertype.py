#Data member types
class Student:
 college = "IMCC" # Class Data Member
 def __init__(self, name, marks):
 self.name = name # Instance Data Member
 self.__marks = marks # Private Data Member
 def display(self):
 print(Student.college)
 print(self.name)
 print(self.__marks)

s1 = Student("Amit", 85)
s2= Student("Neeta",44)
print("Object 1 information\n")
s1.display()
print("\nObject 2 information \n")
s2.display()
