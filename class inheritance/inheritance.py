class a:
    def print(self):
        print("parent class")
class b(a):
    def output(self):
        print("child class")
b1=b()
b1.print()
b1.output()