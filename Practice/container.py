# container
class Student:
 def __init__(self,name):
 self.name = name
class Department:
 def __init__(self):
 self.students = []
 def add_student(self,s):
 self.students.append(s)
 def show(self):
 for s in self.students:
 print(s.name)
d = Department()
d.add_student(Student("Amit"))
d.add_student(Student("Riya"))
d.show()