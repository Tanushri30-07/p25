#print(ord("B"))
#every thing inside a string has a unique code and to find that you have to use ord() function.

#indexing
# every element inside your string can be accesed using index there are two types of indexing
#one is positive starting from 0
#and one is negative starting from -1
"""
s = "robot 876"
print(s[6])

"""
#slicing
#whenever you want to extract a portion of your string you can use slicing there are 3 points in slicing
#[start stop step] 
#these three points take index value of your string
# a = "robot 876"
# print(a[0:9:1])
# print(a[6:9:1])

#default values of slicing
# print(a[::])
# print(a[4::1])

#type conversion
# 1 int() ,2 float() , 3 str() , 4 bool()

#when you have to convert from one data type to another you have to use type conversion
#int float and str are basic but if we talk about bool thee are some falsy values -(0, 0.0,"",False,[],(),{},None)
"""
a = 12
b = 455.8
c = "" 
d = 0
e = "56.2"

print(bool(a))
print(bool(b))
print(bool(c))
print(bool(d))
print(bool(e))

"""

#input and output
# for providing the output you have only one thing and that is print()
# how you can use variables while printing
"""    
name ="tanushri"
age = 19

print("hello how are you",name,"and your age is",age) 

# 2nd way is more simple
name = "tanushri"
age = 19
print(f"Hello how are you {name} and your age is {age}")

"""
#inputs are simple but make sure to have the right data type while taking the inputs
"""
name=input("what is your name:")
age=input("what is your age:") 
age = int(input("what is your age :"))
temp=float(input("what is the temp :"))

"""









