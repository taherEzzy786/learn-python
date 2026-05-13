class A():
    def __init__(self, num):
        self.num=num
    def even(self):
        if self.num%2==0:
            print("even")
        else:
            print("odd")
class B(A):
    def odd(self):
        if self.num>=0:
            print("positive NUM")
        else:
            print("negative NUM")
b1=B(-51)
b1.even()
b1.odd() 