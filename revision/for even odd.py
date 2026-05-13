x=int(input("num= "))
for i in range(1,x):
    x=i+1
    if x%2==0:
        print(x,"even")
    else:
        print(x,"odd")