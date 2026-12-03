#difference between sum of odd numbers and sum of even number
# N = int(input("enter number:"))
# even_sum=0
# odd_sum=0
# for i in range(1,N+1):
#     if i%2==0:
#         even_sum+=i
#     else:
#         odd_sum+=i
# difference = abs(odd_sum-even_sum)
# print(difference)
#count how many numbers having digit zero
# N = int(input("enter count of number:"))    
# count=0

# for i in range(N):
#     num = (input(f"enter number{i+1}:-"))
    
#     if "0" in num:
#         count+=1
    
# print(count)
#count how many numbers ending with 5
# N = int (input("enter number"))
# count = 0
# for i in range(N):
#     if i%10==5:
#         count+=1
# print(count)
#check whether first and last are equal or not
# N = int(input("enter number:-"))
# last = N%10
# while N >= 10:
#     N = N//10
# first = N
# if first == last:
#     print("yes")
# else:
#     print("no")
#Take an integer N as input and print reverse
# n= int(input("enter number:-"))
# rev=0
# while n != 0:
#     rev=rev*10+n%10
#     n = n//10
# print(rev)
#check palindrome
# n= int(input("enter number:-"))
# rev=0
# temp=n
# while n != 0:
#     rev=rev*10+n%10
#     n = n//10
# if rev==temp:
#     print("palindrome")
# else:
#     print("not a palindrome")

#Take an integer N as input and count how many digits in the number are greater than 5.
# n = int(input("enter number:-"))
# count=0
# while n != 0:
#     digit=n%10

#     if digit>5:
#         count+=1
#     n = n//10
# print(count)
#Take an integer N as input and calculate the product of all its digits.
# N = int(input("enter number-"))
# product = 1
# while N != 0:
#     digit=N%10
#     N = N//10
#     product=product*digit
# print(product)

#Check Whether a Number Contains Digit 7
# N = int(input("enter number-"))

# while N != 0:
#     digit=N%10

#     if digit==7:
#         print("present")

#     N = N//10
    
#Take an integer N as input and count how many digits are divisible by 3, including 0.
# N = int(input("enter number-"))
# count = 0
# while N != 0:
#     digit = N%10
#     if digit%3==0:
#         count+=1
#     N = N//10
# print(count)

#Take an integer N as input and create a new number by replacing every digit with 9.
# N = int(input("enter number:-"))
# result=0
# place=1
# while N != 0:
#     digit=N%10
#     result=result+place*9
#     place=place*10
#     N = N//10
# print(result)
#Take an integer N as input and find the second largest digit present in N.
# N = int(input("enter number:-"))
# largest=-1
# secondlargest=-1

# while N != 0:
#     digit=N%10

#     if digit>largest:
#         secondlargest=largest
#         largest = digit
#     elif digit>secondlargest and digit != largest:
#         secondlargest=digit
#     N = N//10
# print(secondlargest)
#Take an integer N as input and check whether every digit of the number is even
# N = int(input("enter number:"))

# while N != 0:
#     digit= N%10
#     if digit%2!=0:
#         print("not every digit is even")
#         break
#     N = N//10
# else:
#     print("yes")
#Take an integer N as input and remove its last digit using arithmetic operations.
# N=int(input("enter number:-"))
# N = N//10
# print(N)
#check strong number
# N=int(input("enter number:-"))
# sum=0
# temp=N

# while N != 0:
#     Z=N%10
#     fact=1
#     for i in range(1,Z+1 ):
#         fact=fact*i
#     sum+=fact
#     N=N//10
# if sum==temp:
#     print("strong number")
# else:
#     print("not a strong number")

#armstrong number
# N=int(input("enter number:-"))
# num=abs(N)
# digits=len(str(num))
# sum=0
# temp=N
# while N != 0:
#     digit=temp%10
#     sum += digit**digits
#     temp=temp//10
# if temp==num:
#     print("armstrong number")
# else:
#     print("not a armstrong number")
# #Take an integer N and a digit D as input. Count how many times digit D appears in N.
# N=int(input("enter number:-"))
# D=int(input("enter number:-"))
# sum=0
# while N != 0:
#     digit=N%10
#     if digit==D:
#         sum+=1
#     N=N//10
# print(sum)
#Take an integer N as input and check whether it is a perfect square using a while loop.
# N=int(input("enter number:-"))
# i=0
# while i*i<=N:
#     if i*i==N:
#         print("Perfect Square")
#         break
#     i += 1
# else:
#     print("Not a perfect square")
#Take an integer N as input and find the largest and second largest distinct digits present 
# in the number.
N=int(input("enter number:-"))
largest=0
secondLargest=0

while N != 0:
    digit=N%10
    if digit>largest:
        largest=digit
                
    elif digit>secondLargest and digit<largest:
        secondLargest=digit
        
       
    N=N//10
print("second largest is:",secondLargest)
print("largest is:",largest)

