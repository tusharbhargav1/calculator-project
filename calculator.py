a = input("enter a number:  ")
if(a.isdigit()):
    a = int(a)
else:
    print("invalid input!,only integer is allowed")

b = input("enter a number:  ")
if(b.isdigit()):
    b = int(b)  
else:
    print("invalid input!,only integer is allowed")
op = input("enter operator:  ")

if(op== "+"):
    print("addition=", a+b)
elif(op== "-"):
    print("subtraction=", a-b)
elif(op =="*" ):
    print("multiplication=", a*b)
elif(op =="/"):
    print("division=", a/b)
elif(op =="%"):
    print("modulus=", a%b)
elif(op =="**"):
    print("exponent=", a**b)
elif(op =="//"):
    print("floor division=", a//b)
else:
    print("invalid operator")


