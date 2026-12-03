# #comparison operators
# #(==,>,<,>=,<=,!=)


# print(12.5 > 2)
# print("ABC"< "ABD") #string compares on the basis of unicode
# print(12 == 12)#True
# print(13.8 > 78)#False
# print(23 != 23) #False
# print(12>=12) #True
# print(bool("") == False) #True


# a = 10
# b = 20
# c = 30
# # when you want to get a single result out of multiple comparison you have to use logical operators, (and, or ,not)
# print(c > a, c > b)# multiple result -> True , True
# print(c>a and c>b) 
# print(12 ==12 and 45!= 23 and 65!=35)
# # and logical operators says all the comparisons must be True

# # or logical operators says out of all the comparison any one must be True
# print(12 ==45 or 45 == 67 or 23 ==23)

# # not operators converts True -> False and False -> True
# print(not 12 == 12)
# print((12 != 45 or 23 == 45 or not 12!= 12)and(bool(34)and 34 == 34)) #True


# #if/else problems
# #write a program in python to check whether a number is positive or negative.
# number = int(input("Enter number:"))
# if number > 0:
#     print("number is positive")
# else:
#     print("number is negative")

# # write a program to check whether a number is even or odd
# number = int(input("Enter number"))
# if (number%2 ==0):
#     print ("number is even")
# else:
#     print("number is odd")

# # write a program to check whether a person is eligible for voting
# age = int(input("enter age :"))
# if age > 18:
#     print("Eligible to vote")
# else:
#     print("Not eligible to vote")

# # write a program to check which of two number is greater
# num1 = int(input("enter num1:"))
# num2 = int(input("enter num2:"))
# if num1>num2:
#     print("num1 is greater than num2")
# elif num2 > num1:
#     print("num2 is greater than num1")
# else:
#     print("both are equal")

# # write a program to check whether a student has passed or failed (passing marks are 40)
# MarksObtained = int(input("Enter marks :"))
# if MarksObtained >= 40:
#     print("student is pass")
# else:
#     print("student is fail")

# # write a program to check whether number is zero or not
# number = int(input("enter number :"))
# if number == 0:
#     print("number is zero")
# else:
#     print("number is not zero")

# # write a program to check whether a number is divisible by 5
# number  = int(input("enter number :"))
# if (number%5 == 0):
#     print(" number is divisible by 5")
# else:
#     print("number is not divisible by 5")

# # write a program to print the maximum of two numbers
# num1 = int(input("enter first number:"))
# num2 = int(input("enter second  number:"))
# if num1 > num2:
#     print(f"maximum number is {num1}")
# else:
#     print(f"maximum number is {num2}")

# #write a program to check whether the temperature is hot or not.consider temperature above 30 degree celsius as hot
# temp = float(input("enter temperature:"))
# if temp > 30:
#     print("temperature is hot")
# else:
#     print("temperature is not hot")

# # write a program that checks whether the entered password is correct 
# password = (input("enter password:"))
# if pass





# ch = input("enter a chare :- ")

# if ch in "aieouAEIOU":
#     print("vowel")
# else:
#     print("consonant")



# a = int(input("enter a "))
# b = int(input("enter b "))
# c = int(input())




# age = int(input("enter age"))
# if age < 5:
#     print("the ticket is free")
# elif 5<=age<=17:
#     print("the ticket cost 100")
# elif 18<=age<=59:
#     print("the ticket is 200")
# else:
#     print("the ticket is 120")

# write a python program to check exam eligibility
attendence = int(input("attendence percentage :"))
if attendence>=75:
    print("eligible for exam")











