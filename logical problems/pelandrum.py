n=int(input("value= "))
s=0
t=n
while n>0:
    x=n%10
    s=s*10+x
    n=int(n/10)
    if s==t:
        print("palandrum") 
    else:
        print("not a palandrum")
    