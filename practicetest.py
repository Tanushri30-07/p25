#count numbers divisible by 3 and 5
# N = int(input("enter number:-"))
# count = 0
# for i in range(1,N+1):
#     if i%3==0 and i%5==0:
#         count += 1
#         print(count)
# check if number is prime
# N = int(input("enter number:-"))
# count = 0
# for i in range(1,N+1):
#     if N%i==0:
#         count += 1
# if count == 2:
#     print("pime")
# else:
#     print("not prime")
# count the number of digits using loop





#find the hcf using a for loop
# a = int(input("enter number:-"))
# b = int(input("enter number:-")) 
# for i in range(1,a+1,1):
#     if a%i==0:
# for j in range(1,b+1,1):
#     if b%i==0 :
#         print(j)
# if i==j:
#     print(i)
#single page application
#Django aap(e-commerce)
#sum of digits
# N = int(input("enter number:-"))
# sum = 0
# while N != 0:
#     sum = sum + N%10
#     N = N//10
# print(sum)
#print the reverse of a number
# N = int(input("enter number:-"))
# rev = 0
# while N != 0:
#     rev = rev*10 + N%10
#     N = N//10
# print(rev)
#palindrome number
# N = int(input("enter number:-"))
# rev = 0
# temp = N
# while N != 0:
#     rev = rev*10 + N%10
#     N = N//10

# if rev==temp:
#     print("palindrome")
# else:
#     print("not a palindrome")
#Take an integer as input and print its reverse
# N = int(input("enter number:-"))
# rev = 0
# while N != 0:
#     rev = rev*10 + N%10
#     N =  N//10
# print(rev)
# check palindrome number
# N = int(input("enter number:-"))
# rev = 0
# temp = N
# while N != 0:
#     rev = rev*10 + N%10
#     N = N//10
# if rev == temp:
#     print("palindrome")
# else:
#     print("not a palindrome")
# counts digits greater than 5 in a number
# N = int(input("enter number:-"))
# count = 0
# while N != 0:
#     digit = N%10
#     if digit>5:
#         count += 1
#     N =N//10
# print(count)
# product of digits
# N = int(input("enter number:-"))
# product = 1
# while N != 0:
#     digit  = N%10
#     N = N//10
#     product = product*digit
# print(product)
#check whether number contains 7
# N = int(input("enter number:-"))
# while N != 0:
#     digit = N%10
#     if digit == 7:
#         print("yes")
#         break
#     N = N//10
# else:
#     print("no")
#count digits divisible by 3
# N = int(input("enter number:-"))
# count = 0
# while N != 0:
#     digit = N%10
#     if digit%3==0:
#         count += 1
#     N = N//10
# print(count)
#Replace every digit with 9
# N = int(input("enter number:-"))
# if N == 0:
#     print(9)
# else:
#     result=0
#     place=1

#     while N > 0:
#         result = result + 9*place
#         place = place*10
#         N = N//10
#     print(result)
# find second largest digit
# N = int(input("ener number :-"))   
# while N != 0:............
#check whether all digits are even......
# check strong number
# N =  int (input("enter  number:-"))
# sum = 0
# temp = N 
# while N != 0:
#     z = N%10
#     fact = 1
#     for i in range(1,z+1):
#         fact = fact*i
#     sum += fact
#     N = N//10
# if sum == temp:
#     print("N is a strong number")
# else:
#     print("not a strong number")
# number guessing game(1-100)
# import random
# num = random.randint(1,100)
# tries = 0
# while True:
#     tries += 1
#     guess = int(input("guess your number between 1-100"))

#     if guess == num:
#         print(f"congratulation you won in {tries} tries")
#         break
#     elif guess > num:
#         print("go a bit lower")
#     else:
#         print("go a bit higher")

   


#pattern printing
# for printing square
# for i in range(5):
#     for j in range(5):
#         print("*",end="  ")
#     print()
# for print right angle triangle
# for i in range(5):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()
# for printing inverted right angle triangle
# n = int(input("enter number"))
# for i in range(n,0,-1):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()

# for i in range(1,n+1):
#     for j in range(1,n-i+1+1):
#         print("*",end=" ")
#     print()
# for i in range(1,n+1):
#     for j in range(n):
#         print(" ", end=" ")
#     for k in range(n):
#         print("*",end="")
#     print()
# N = 5
# for i in range(1,N+1):
#     for j in range(1,i+1):
#         print(" ",end="")
#     for k in range(1,N+1):
#         print("*" ,end="")
#     print()
# N = 5
# for i in range(1,N+1):
#     for j in range(1,N-i+1+1):
#         print(" ",end="")
#     for k in range(1,N+1):
#         print("*" ,end="")
#     print()
# N = 5
# for i in range(1,N+1):
#     for j in range(1,i+1):
#         print(" ",end="")
#     for k in range(1,N+1):
#         print("*" ,end="")
#     print()
# N = 5
# for i in range(1,N):
#     for j in range(1,N-i+1):
#         print(" ",end="")
#     for k in range(1,N+1):
#         print("*" ,end="")
#     print()
# N = 5
# for i in range(1,N+1):
#     for j in range(1,N-i+1):
#         print(" ",end="")
#     for k in range(1,i+1):
#         print("*" ,end="")
#     print()
N = 5
for i in range(1,N+1):
    for j in range(1,i+1):
        print(" ",end="")
    for k in range(1,N-i+1+1):
        print("*" ,end="")
    print()