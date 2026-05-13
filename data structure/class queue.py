class A():
    def __init__(self):
        self.queue = []
    def inserton(self):
        print("perform insertion operataion")
        self.queue.append("a")
        self.queue.append("b")
        self.queue.append("c")
    def deletion(self):
        print(self.queue.pop(0))
        print(self.queue.pop(0))
        print(self.queue.pop(0))
        print("data deleted")

A1=A()
A1.inserton()
A1.deletion() 