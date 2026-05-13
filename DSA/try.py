try:
    num1=int(input("Enter num1= "))
    num2=int(input("Enter num2= "))
    ans=num1/num2
except ZeroDivisionError:
    print("never divide by zero")
except ValueError:
    print("Enter new num")
else:
    print("My Answer = ", ans)
finally:
    print("execute normaly")