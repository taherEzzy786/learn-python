def revers(n):
    s=0
    while n>0:
        x=int(n%10)
        s=s*10+x
        n=int(n/10)
        print(s)
revers(123)
