M0=int(input("Enter your roll No.="))
M1=input("Enter Name: ")
M2=int(input("Enter your English Marks="))
M3=int(input("Enter your Maths Marks="))
M4=int(input("Enter your hindi Marks="))
M5=int(input("Enter your science Marks="))
Total_marks=M2+M3+M4+M5
print(Total_marks)
percentage=(Total_marks/4)
print(percentage)
if percentage>=90:
    print("garde A")
elif percentage>=75:
    print("grade B")
elif percentage>=60:
    print("grade c")
else:
    print("fail")