#Delegation exmaple 2
class Account:
 def display(self):
 print("Account Details")
class Bank:
 def __init__(self):
 self.acc = Account()
 def show(self):
 self.acc.display()
b = Bank()
b.show()
