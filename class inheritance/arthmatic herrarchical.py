#herrarchical inheritance
class A():
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def add(self):
        z=self.x + self.y
        print("Addition:", z)
class B(A):
    def sub(self):
        z=self.x - self.y
        print("Subtraction:", z)
class C(A):
    def multiply(self):
        z=self.x * self.y
        print("Multiplication:", z)
class D(A):
    def divide(self):
        z=self.x / self.y
        print("Division:", z)
b1=B(10, 5)
b1.add()
b1.sub()
c1=C(10, 5)
c1.multiply()
d1=D(10, 5)
d1.divide()