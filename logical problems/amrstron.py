n=int(input("no.= "))
s=int(0)
while n!=0:
    x=int(n%10)
    s1=s+x*x*x
    n=int(n/10)
    if n==s1:
        print("amrstrong")
    else:
        print("not")