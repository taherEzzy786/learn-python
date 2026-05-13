class A():
    def input(self):
        print("parent")
class B(A):
    def show(self):
        print("child1")
class C(A):
    def display(self):
        print("child2")
class D(A):
    def show2(self):
        print("child3")
b1=B()
b1.input()
b1.show()
c1=C()
c1.input()
c1.display()
d1=D()
d1.input()
d1.show2()     