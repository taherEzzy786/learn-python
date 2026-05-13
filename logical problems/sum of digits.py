n=int(input("no.= "))
s=int(0)
while n!=0:
    x=int(n%10)
    s=s+x
    n=int(n/10)
    print(s)
    