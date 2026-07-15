a = int(input("enter a number:  "))
b= int(input("enter a number:  "))
op = input("enter operator:  ")

if(op== "+"):
    print("addition=", a+b)
elif(op== "-"):
    print("subtraction=", a-b)
elif(op =="*" ):
    print("multiplication=", a*b)
elif(op =="/"):
    print("division=", a/b)
else:
    print("invalid operator")


