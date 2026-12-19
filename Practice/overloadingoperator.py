# Operator Overloading
class Student:
 def __init__(self, marks):
 self.marks = marks
 def __add__(self, other):
 return self.marks + other.marks
#s1 = Student(int(input("Enter value ")))
s2 = Student("50")
s1= Student("Good ")
print("Total: ",s1 + s2)
