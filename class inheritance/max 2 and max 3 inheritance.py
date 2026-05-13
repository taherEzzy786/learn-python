#single inheritance
class A():
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def max2(self):
        if self.x>self.y:
            print("X is max")
        else:
            print("Y is max")
class B(A):
    def max3(self):
        if self.x>self.y and self.x>self.z:
            print("X is max")
        elif self.y>self.x and self.y>self.z:
            print("Y is max")
        elif self.z>self.x and self.z>self.y:
            print("Z is max")
b1=B(10, 87, 97)
b1.max2()
b1.max3()