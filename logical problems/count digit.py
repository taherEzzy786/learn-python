x=int(input("value= "))
s=0
while x>0:
    y=x%10
    s+=1
    x=int(x/10)
    print(s)