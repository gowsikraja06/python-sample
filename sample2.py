a=int(input())
b=int(input())
c=int(input())
operation=input("enter the operation :").lower()
if operation=="add":
    print("the sum is :",a+b+c)
elif operation=="sub":
    print("the difference is :",a-b-c)
elif operation=="mul":
    print("the product is :",a*b*c)
elif operation=="div":
    print("the quotient is :",a/b/c)
else:
    print("invalid operation")
