#multilevel inheritanc
class A():
    def __init__(self, num):
        self.num = num
    def positive(self):
        if self.num > 0:
            print("num is positive")
        else:
            print("num is not positive")
class B(A):
    def negative(self):
        if self.num < 0:
            print("num is negative")
        else:
            print("num is not negative")
class C(B):
    def leapyear(self):
        if (self.num % 4 == 0):
            print("leap year")
        else:
            print("not leap year")
C1=C(-2021)
C1.positive()
C1.negative()
C1.leapyear()