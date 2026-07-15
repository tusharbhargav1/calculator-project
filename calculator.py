a = int(input("enter a number  "))
b= int(input("enter a number  "))
op = input("enter operator  ")
if(op== "+"):
    print("addition=", a+b)
if(op== "-"):
    print("subtraction=", a-b)
if(op =="*" ):
    print("multiplication=", a*b)
if(op =="/"):
    print("division=", a/b)


#Q: Takes the following inputs from the user:
# Student Name
# Math Marks
# Science Marks
# English Marks
# Convert all marks to integer using type casting.
#Calculate the average of the three subjects.
#Apply the following conditions:
# If any subject has marks less than 35, print "Fail".
# Otherwise:
# Average 90 or above → Print Grade A
# Average 75 or above → Print Grade B
# Average 60 or above → Print Grade C
# Otherwise → Print Grade D
 
# ANS : 
# n = input("enter student's name")
# marks1 = int(input("enter math marks"))
# marks2 = int(input("enter science marks"))
# marks3 = int(input("enter english marks"))
# average = (marks1+ marks2 + marks3) / 3
# print(average)
# if(marks1 or marks2 or marks3 <= 35):
#     print("fail")
# if(average>=90):
#     print("grade A")
# elif(average>=75):
#     print("grade B")
# elif(average>=60):
#     print("grade C")
# else:
#     print("grade D")
 


# Number Guessing Game 
# import random
# number = random.randint(1,10)
# print(number)
# guess = int(input("enter the number"))
# if(guess == number):
#     print("congratulation ! you guess correct number")
# elif(guess < number):
#     print("low! incorrect number")
# else:
#     print("high! incorrect number")

#Q:..Take the following inputs from the user:

# Customer Name
# Customer Age
# Item Name
# Price of One Item
# Quantity

# 2.Store all the information in the following nested dictionary format:
# 3. Convert all numeric inputs using type casting.
# 4. Calculate the total bill:
# total = price × quantity

# name1 = input("enter the customer name ")
# age1 = int(input("enter the customer age "))
# name2 =input("enter the item name ")
# price1 =int(input("enter price of item "))
# quantity1 =int(input("enter quantity "))
# dict1 = {"cname":name1,"age":age1}
# # print(dict1)
# dict2 = {"iname":name2,"price":price1,"quantity":quantity1}
# dict = {
#     "dict1":dict1,
#     "dict2":dict2
# }
# print(dict)
# print("total_bill=",price1*quantity1)

#Q . Apply discount using if-elif-else:

# If the customer is a member and the total bill is ₹3000 or more, give a 20% discount.
# Else if the customer is a member, give a 10% discount.
# Else if the total bill is ₹5000 or more, give a 5% discount.
# Otherwise, no discount.
# ..  Print:
# Customer Details
# Order Details
# Total Bill
# Discount Amount
# Final Payable Amount

# bill = int(input("enter a number "))


# name1 = input("enter the customer name ")
# age1 = int(input("enter the customer age "))
# name2 =input("enter the item name ")
# price1 =int(input("enter price of item "))
# quantity1 =int(input("enter quantity "))
# dict1 = {"cname":name1,"age":age1}
# # print(dict1)
# dict2 = {"iname":name2,"price":price1,"quantity":quantity1}
# dict = {
#     "dict1":dict1,
#     "dict2":dict2
# }
# print(dict)
# print("total_bill=",price1*quantity1)
# member = input("enter member or non_member ")
# total_bill = price1*quantity1


# print("customer detail=",name1)
# print("order detail=", price1,quantity1 )
# print("total bill=",price1*quantity1)
# # print("discount amount=", (discount/100)*bill)
# # print("final payable amount=",bill-discount)

# if total_bill>=3000 or member=="member":
#     print("20% discount=",(20/100)*total_bill)
# elif( total_bill>=5000):
#     print("5% discount=",(5/100)*total_bill)
# elif(member=="member"):
#     print("10% discount=", (10/100)*total_bill)
# else:
#     print("no discount")