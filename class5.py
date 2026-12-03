#if number is positive check whether it is greater than 10 or not if the number is negative print not positive 
num = int (input("enter num :-"))
if num > 0:
    print("positive")
    if num >10:
        print("positive and greater than 10")
    else:
        print("positive and less than 10")
else:
    print("negative")


#number check
#take a number from user if the number is even check whether it is divisible by 4 if the number is odd print odd number

num=int(input("enter a num"))
if num%2==0 and num%4==0:
    print("even and divisible by 4")
elif num%2==0 and num%4!=0:
    print("even and not divisible by 4")
else:
    print("odd number")

# nesting method
if num%2==0:
    if num%4==0:
        print("even and divisible by 4")
    else:
        print("even and divisible by 4")
else:
    print("odd number")

#assume that correct pin is 1234 and the account balance is 5000 ask the user to enter their pin if the pin is correct


pin = int(input("enter the pin"))
if pin == 1234:
    amount= int(input("enter the amount"))
    if amount <= 5000:
        print("withdrawl success")
    else:
        print("garib ho aap")
else:
    print("incorrect pin")

#




a = int(input("enter a -"))
b = int(input("enter b -"))
if a >= b:
    if a%2 ==0:
        print("a is greater than b and even")
    else:
        print("a is greater than b and odd")
else:
    if b%2==0:
        print("b is greater than a and even")
    else:
        print("b is greater than a and odd")

#E-commerce return system
category = input("enter a category:-")
days = int(input("enter days since perchase:-"))
opened =bool(input("product opened(yes/no):-"))
if category == "electronics":
    if days<=7:
        if opened == "no":
            print("return accepted")
        else:
            print("return depends on condition")
    else:
        print("return period expired")
elif category == "cloting":
    if days<=15:
        if opened =="no":
            print("return accepted ")
        else:
            print ("return accepted with condition")
    else:
        print("return period expired")
elif category == "food":
    print("food items cannot be returned")
else:
    print("invalid product category")
