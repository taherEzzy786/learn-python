def amrstron(n):
    sum=0
    while n!=0:
        x=int(n%10)
        sum=sum*x*x*x
        n=int(n/10)
        if n==sum:
            print("amrstrong")
        else:
            print("not")
amrstron(121)