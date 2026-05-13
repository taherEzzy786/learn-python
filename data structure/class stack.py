class A():
    def __init__(self,):
        self.stack=[]
    def insertion(self):
        self.stack.append("a")
        self.stack.append("b")
        self.stack.append("c")
        self.stack.append("d")
        print("data inserted in stack")
        print(self.stack)
    def deletion(self):
        print(self.stack.pop())
        print(self.stack.pop())
        print(self.stack.pop())
        print(self.stack.pop())
        print("data deleted")
a1=A()
a1.insertion()
a1.deletion()