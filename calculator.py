print("this is our calculator")
print("1.addition\n2.substaction\n3.multiplicaton\n4.divison")

first_val=int(input("enter a number :"))
second_val=int(input("enter another value :"))
operation=int(input("select from the available options to perform desired operation :"))
ans=0
if operation>4 or operation<1:
    print("invalid input enter options available above")
else:
    if operation==1:
        ans=first_val+second_val

    elif operation==2:
        ans=first_val-second_val

    elif operation==3:
        ans=first_val*second_val

    else:
        ans=first_val//second_val   

    print(ans)