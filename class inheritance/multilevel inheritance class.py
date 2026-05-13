class a:
    def printA(self):
        print("baap class")
class b(a):
    def printB(self):
        print("beta class")
class c(b):
    def printC(self):
        print("pota class")
c1=c()
c1.printA()
c1.printB()
c1.printC()