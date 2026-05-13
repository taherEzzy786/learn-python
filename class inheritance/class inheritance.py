class A():
    def __init__(self,a,b):
        self.a=a
        self.b=b
    def add(self):
        c=self.a+self.b
        print(c)
class B(A):
    def sub(self):
        c=self.a-self.b
        print(c)
b1=B(10,5)
b1.add()
b1.sub()