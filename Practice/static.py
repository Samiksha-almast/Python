# static method demo
class Calculator:
 @staticmethod
 def area_rectangle(length, width):
 return length * width
print(Calculator.area_rectangle(10, 5))
