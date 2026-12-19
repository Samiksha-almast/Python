
# Multiple Delegation
class Printer:
 def print_doc(self):
 print("Printing Document")
class Scanner:
 def scan_doc(self):
 print("Scanning Document")
class Photocopier:
 def __init__(self):
 self.printer = Printer()
 self.scanner = Scanner()
 def do_work(self):
 self.printer.print_doc()
 self.scanner.scan_doc()
p = Photocopier()
p.do_work()
