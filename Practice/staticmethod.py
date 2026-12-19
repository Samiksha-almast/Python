#Static method example 2
class Temperature:
 @staticmethod
 def celsius_to_fahrenheit(c):
 return (c * 9/5) + 32
print(Temperature.celsius_to_fahrenheit(30))