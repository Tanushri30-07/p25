# a = 145
# temp = a
# sum = 0
# while a != 0:
#     fact = 1
#     for i in range(1,a%10):
#         fact = fact*i
#     sum = sum + fact
#     a = a//10
# if temp==sum:
#     print("strong number")
# else:
#     print("not a strong number")


# parameters and argument
#whenever we want to accept a value in a function you to use parameters
#def addition(a):#-> parameters
    # print(a)
#whenever you want to provide values to those parameters you have to use  arguments
#addition(12)#->positional arguments

#return
# def hello():
#     return"how are you"
# a = hello()
# print(a)

# def strongnumber(a):
#     temp = a
#     sum = 0
#     while a != 0:
#         fact = 1
#         for i in range(1,a%10):
#             fact = fact*i
#             sum = sum + fact
#             a = a//10
#     if temp==sum:
#         print(temp)
    
# for i in range(1,100001):
#     print(strongnumber(i))



#types of parameters and arguments
# default parameter
#we have to provide a default value to our parameters but it cannot be created before a normal parameter

# def additional(a,b=10):
#     print(a+b)
# additional()

#positional vs default arguments
# def xyz(a,b,c):
#     print(a,b)
# xyz(12,c=34,b=67)
#Create a function add() that takes two numbers as arguments and returns their sum.
# def add(a,b):
#     return a + b
# result=add(10,20)
# print(result)
#Create a function check_even_odd() that takes a number and returns whether it is Even or Odd.
# def check_even_odd(a):
#     if a%2==0:
#         return"even"
#     else:
#         return"odd"
# print(check_even_odd(4))
# print(check_even_odd(9))
#Create a function square() that takes a number and returns its square.
# def square(a):
#     return a*a
# result=square(6)
# print(result)
#Create a function maximum() that takes two numbers and returns the greater number.
# def maximum(a,b):
#     if a>b:
#         return a
#     elif b>a:
#         return b
#     else:
#         return "a=b"
# result=maximum(8,4)
# print(result)
#Create a function check_number() that takes a number and
#  checks whether it is Positive, Negative, or Zero.
# def check_number(a):
#     if a>0:
#         return"positive"
#     elif a<0:
#         return"negative"
#     else:
#         return"a=0"
# result=check_number(-6)
# print(result)
#Create a function simple_interest() that takes P, R, and T and returns the Simple Interest.
# def simple_interest(P,R,T):
#     return (P*R*T)/100
# result=simple_interest(1000,5,2)
# print(result)
#Create a function cube() that takes a number and returns its cube
# def cube(a):
#     return a*a*a
# result=cube(3)
# print(result)
#Create a function eligible() that takes age as an argument.
#if age is 18 or above, return "Eligible", otherwise return "Not Eligible".
# def eligible(age):
#     if age>=18:
#         return "eligible"
#     else:
#         return "not eligible"
# result=eligible(15)
# print(result)
#Find Factorial
#Create a function factorial() that takes a number and returns its factorial.
# def factorial(a):
#     fact=1
#     for i in range(1,a+1):
#         fact=fact*i
#     return fact
# result=factorial(5)
# print(result)
#Create a function count_digits() that takes a number and returns the total number of digits.
# def count_digits(a):
#     return len(str(abs(a)))
# print(count_digits(12345))

