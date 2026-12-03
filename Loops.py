
# #Range functionvar = range(20,50,1)

# for nums in var:
#     print("Hello Sheryians")

# for i in range(26,51,1):
#     print(i)
# for i in range(100,201,1):
#     print(i)
# for i in range(-32,42,1):
#     print(i)
# for i in range(10,-29,-1):
#     print(i)
# for i in range(7,71,7):
#     print(i)

# a = int(input("which table app batao:-"))
# for i in range(a,(a*10)+1,a):
#     print(i)

# practice question
# 1
# N = int(input("enter number:-"))
# for i in range(1,N+1,1):
#     print(i)
# 2
# N = int(input("enter number:-"))
# for i in range(2,N+1,2):
#      print(i)
# 3
# N = int(input("enter number:-"))
# for i in range(1,N+1,2):
#      print(i)
# 4
#print natural number upto N
# N = int(input("enter number:-"))
# for i in range(1,N+1,1):
#      print(i)
#print natural number from n to 1
# N = int(input("enter number:-"))
# for i in range(N,0,-1):
#      print(i)
# print the table of number N
# eg 5
#5*1=5(like this)
# N = int(input("enter number:-"))
# for i in range(1,11,1):
#      print(f"{N}*{i}={N*i}")
# print the sum natural number from 1-n
# N = int(input("enter number:-"))
# sum = 0
# for i in range(1,N+1,1):
#      sum = sum + i
# print(f"sum of 1- {N} is {sum}")
#print the factorial of a number N
# N = int(input("enter number:-"))
# multiplication = 1
# for i in range(1,N+1,1):
#      multiplication= multiplication*i
# print(multiplication)
#Take a string as a input from the user and use loop to print each character on a  separate line
# S =(input("ENTER STRING :-"))
# for i in S:
#      print(i)
# write a program to print multiplication table of -6
# for i in range(-6,-61,-6):
#     print(i)
# Take an integer N as input from the user and print the square of each number from 1 to N
# N = int(input("enter number:-"))
# for i in range(1,N+1):
#     print(i**2)
# Take an integer N as input from the user and print all the numbers from 1 to N that are multiples of 5
# N = int(input("enter number:-"))
# for i in range(1,N+1):
#     if i%5 == 0:
#      print(i)
# Take an integer N as input from the user and count how many even numbers are present from 1 to N
# N = int(input("enter number:-"))
# count = 0
# for i in range(1, N+1):
#    if i%2 == 0:
#       count = count + 1
# print("count of even numbers:",count)
#Take an integer N as input from the user and print all even numbers from 1 to N
# N = int(input("enter number:-"))
# sum = 0
# for i in range(1, N+1):
#    if i%2 == 0:
#       sum = sum + i
# print(sum)
#Take an integer N as input from the user and print all the even numbers from N - 1 in reverse order
# N = int(input("enter number:-"))
# for i in range(N,0,-1):
#     if i%2==0:
#         print(i)
#Take N numbers as input and count how many of them are positive  # doubt
# N = int (input("enter number :-"))
# count = 0
# for i in range(N):
#     num = int(input("enter number:-"))
#     if num > 0:
#         count = count +1
# print(count)
# Take astring as input and count the total number of vowels in it
# S = (input("enter string:-"))
# count = 0
# for ch in S:
#     if ch in "aeiouAEIOU":
#         count = count + 1
# print("Total Vowel:" , count)
# find the factors of N
# N = int(input("enter number:-"))
# for i in range (1,N+1):
#     if N%i==0:
#         print(i)
# count the numbers of factorial of n   
# N = int(input("enter number:-"))
# count = 0
# for i in range (1,N+1):
#     if N%i==0:
#         count += 1
# print(count)    
# check the number whether it is prime or not
# N = int(input("enter number:-"))
# count = 0
# for i in range(1,N+1):
#     if N%i==0:
#         count += 1
# if count == 2:
#     print("prime number")
# else:
#     print("composite number")
#weekly attendence analysis
# present = 0
# absent = 0
# for i in range(7):
#     status = input("enter attendence(P/A): ")
#     if status == "P":
#         present += 1
#     elif status == "A":
#         absent += 1
# print("total present days:", present)
# print("total absent days:",absent)
# Product quality analysis
# passed = 0
# failed = 0
# for i in range(10):
#     status = input("enter passed/failed:")
#     if status == "passed":
#         passed += 1
#     elif status == "failed":
#         failed += 1
# print(passed)
# print(failed)
#monthly saving analysis
# sum = 0
# days = 0
# for i in range (7):
#     savings = int(input("savings:-"))
#     sum += savings
#     if savings>500:
#         days += 1
# print("total saving:",sum)
# print("saving is greater than 500:",days)
# electricity consumption analysis
# sum = 0
# days = 0
# for i in range (7):
#     consumption = int(input("consumptions:-"))
#     sum += consumption
#     if consumption>10:
#         days += 1
# print("total saving:",sum)
# print("consumption is greater than 10:",days)
# attendence eligibility
# present = 0
# absent = 0
# for i in range(10):
#      status = input("enter attendence(P/A): ")
#      if status == "P":
#          present += 1
#      elif status == "A":
#          absent += 1
# print("total present days:", present)
# print("total absent days:",absent)
# check whether it is prime or not
# N = int(input("enter number:-"))
# for i in range(2,N//2+1):
#     if N%i==0:
#         print("composite number")
#         break
# else:
#     print("prime number")

# print prime number from 1-/n
# N = int(input("enter range:-"))
# for j in range(2,N+1):
#     for i in range(2,(j//2)+1):
#         if j%i==0:
#            break

#     else:  
#         print(j)

# find highest common factor between two numbers
#23/09/2026
# take an integer N as input and count how many numbers are divisible by 3
# N = int(input("enter number:-"))
# count = 0
# for i in range(1,N+1):
#     if i%3 != 0:
#         continueN
#     count += 1
# print(count)
#Take N number as input and determine the largest number among them
# n = int(input("enter how many numbers:"))
# largest = 0
# for i in range(n):
#     number = int(input("enter number:-"))

#     if number > largest:
#         largest =  number
# print(largest)
# with continue
# n = int(input("enter how many numbers:"))
# largest = None
# for i in range(n):
#     number = int(input("enter number:-"))

#     largest =  number
# print(largest)
#Take N numbers as input take their average
# N = int(input("Total number:-"))
# sum = 0
# for i in range(N): 
#     num = int(input("enter number:-"))
#     sum += num
# Average = sum/N
# print(Average)
#Take an integer N as input and check whether it is a perfect number
# N = int(input("enter number:-"))
# sum = 0
# for i in range(1,N):
#     if N%i == 0:
#         sum += i
# if sum == N:
#     print("perfect number")
# else:
#     print("not a perfect number")
#Print number divisible by 10
# N = int(input("enter number:-"))
# for i in range(1,N+1):
#      if i%10 == 0:
#           print(i)



