#single inheritance
class A():
    def __init__(self, num):
        self.num = num
    def factorial(self):
        c=1
        for i in range(1, self.num+1):
            c=i*c
            print(c)
class B(A):
    def sum_of_natural_no(self):
        a=0
        for i in range(0, self.num+1):
            a=i+a
            print(a)
b1=B(10)
b1.factorial()
b1.sum_of_natural_no()