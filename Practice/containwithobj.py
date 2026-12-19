 container class with no. of objects
class Passenger:
 def __init__(self, name):
 self.name = name
class Bus:
 def __init__(self):
 self.passengers = []
 def add_passenger(self, p):
 self.passengers.append(p)
 def show(self):
 for p in self.passengers:
 print(p.name)
bus = Bus()
bus.add_passenger(Passenger("Ram"))
bus.add_passenger(Passenger("Shyam"))
bus.show()
print("Number of passengers are : ",len(bus.passengers))