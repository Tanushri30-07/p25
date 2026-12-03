#list

#1.()-> tuples
#2.[]->list
#3.{}->set,dictionary
#heterogenous nature you can store multiple data types eg:-
# a = ["harsh",28,True,12.2,print()]
#indexing same as string
#mutable nature
# l = [10,20,30,40,50]
#loops on list:
# l = [10,20,31,41,50]
#loops on values
# for i in l:
#     if i%2==0:
#         print(i)
# #loops on index
# for i in range(len(l)):
#     print(f"{i} -> {l[i]}")

# # list methods
# l = []
# l.append()
# print(dir(list))


# l =[10,20,30]
# l.append(40)
# print(l)
# a=[1,1,1,2,2,2,2,1,1]
# print(a.count(1))
# a.extend(range(10))
# print(a)
# a.insert(0,"hello")
# print(a)
# a=[10,20,30]
# popped= a.pop(1)
# print(a)
# print(popped)
# a.reverse()
# print(a)
# a=[23,99,66,45,98,56]
# a.sort(reverse=True)#for printing in descending order
# print(a)

# a=[10,20,30,40,50]
# b=[]
# for i in range(len(a)-1,-1,-1):
#     b.append(a[i])
# print(b)


# a=[10,20,30,40,50,60,70,80,90,100]
# temp=len(a)-1
# for i in range(0,(len(a)-1)//2):
#     a[i],a[temp]=a[temp],a[i]
#     temp=temp-1

# print(a)
#reverse the list using two pointer approach
# list=[10,20,30,40,50]
# n=len(list)
# for i in range(0,n//2):
#     list[i],list[n-i-1]=list[n-i-1],list[i]
# print(list)
#print positive and negative elements separately ignore zero
# list=[10,-5,20,-3,0,8]
# print("positive:",end="")
# for  i in list:
#     if i>0:
#         print(f"{i}",end=" ")
# print("negative:",end="")
# for i in list:
#     if i<0:
#         print(f"{i}",end=" ")

#mean of list
# list=[10,20,30,40,50]
# sum=0
# for i in list:
#     sum+=i
# print(f"Mean->{sum/len(list)}")
#find the greatest element and its index
# list=[2,96,69,77,145,20]
# largest=list[0]
# index=0
# for i in range(1,len(list)):
#     element=list[0]
#     if i>largest:
#         largest=i
#         index=i
# print(f"largest is {largest} at index {index}")
#Create a list of integers and separate the even and odd numbers into two different lists.
# list=[2,17,4,5,12,20]
# even_number=[]
# odd_number=[]

# for i in list:
    
#     if i%2==0:
#         even_number.append(i)
#     else:
#         odd_number.append(i)
# print(even_number)
# print(odd_number)
##Create a list and remove duplicate elements without using set().
# list=[1,2,3,2,8,6,1,3,6]
# list2=[]
# for i in list:
#     element=list[0]
#     if i==element:
#         list2.append()








#find missing number
#a list contains number from 1 to N,but one number is missing write a program to find missing number
# list=[1,2,4,5]
# n=len(list)
# original_n=n+1
# original_sum=0
# for i in range(1,original_n+1):
#     original_sum+=i
# real_sum=0
# for elem in list:
#     real_sum+=elem
# missing=original_sum-real_sum
# print(missing)
# #check whether the list is sorted or not  and are arranged in ascending order.,
# list=[10,20,30,40,50]
# n=len(list)

# is_sorted=True
# for i in range(0,n-1):
#     if list[i]>list[i+1]:
#         is_sorted=False
#         break
# if is_sorted:
#     print("list is sorted")
# else:
#     print("list is  not sorted")
# #check whether the kist reads the same from front to back
# list=[2,3,15,15,3,2]
# n=len(list)
# is_palindrome=True

# for i in range(n//2):
#     if list[i] != list[n-i-1]:
#         is_palindrome=False
#         break
# if is_palindrome:
#     print("palindrome")
# else:
#     print("not a palindrome")
# practice questionsp
#Create a list of numbers and find the smallest element without using the min() function.
# l=[7,89,6,2,57]
# n=len(l)
# smallest=l[0]
# for i in range(n):
#     if l[i]<smallest:
#         smallest=l[i]
# print(smallest)
#Create a list and count the number of positive and negative elements. Ignore zeros.
# l=[9,4,-5,6,-2,0]
# count_positive=0
# count_negative=0
# for i in range(len(l)):
#     if l[i]>0:
#         count_positive+=1
#     elif l[i]<0:
#         count_negative+=1
# print(count_positive)
# print(count_negative)
#Create a list of numbers and calculate the average of all its elements.
# l=[5,8,9,80,67,4]
# n=len(l)
# sum=0
# for i in range(n):
#     sum+=l[i]
# average=sum/n
# print(average)
#Create a list and count how many times a given number appears in it.
# l=[2, 4, 2, 6, 2, 8]
# print(l.count(2))

#Create a list and print the elements present at even indices (0, 2, 4, …).
# l=[2,4,6,7,0,5,98,23]
# b=[]
# for i in range(len(l)):
#     if i%2==0:
#         b.append(l[i])
# print(b)
#Create a list and find the second largest distinct element without using sort() or max().
# l=[10, 25, 15, 40, 30]
# largest=float('-inf')
# second_largest=float('-inf')
# for i in range(len(l)):
#     if l[i]>largest:
#         second_largest=l[i]
#         largest=l[i]
#     elif l[i]>second_largest and l[i]<largest:
#         second_largest=l[i]
# print(second_largest)
#Create a list and replace every negative element with 0.
# l=[10, -5, 20, -8, 7]
# for i in range(len(l)):
#     if l[i]<0:
#         l[i]=0
# print(l)
#Create a list of numbers and calculate the sum of all its elements.
# l=[10, 20, 30, 40]
# sum=0
# for i in range(len(l)):
#     sum+=l[i]
# print(sum)
#Create a list of numbers and find the largest element without using the max() function
# l=[12, 45, 23, 67, 34]
# largest=float('-inf')
# for i in range(len(l)):
#     if l[i]>largest:
#         largest=l[i]
# print(largest)
#Create a list and reverse its elements without using the reverse() method
# l=[10, 20, 30, 40, 50]
# n=len(list)
# for i in range(0,n//2):
#     list[i],list[n-i-1]=list[n-i-1],list[i]
# print(list)
#Create a list of integers and separate the even and odd numbers into two different lists.
# l=[1, 2, 3, 4, 5, 6]
# a=[]
# b=[]
# for i in range(len(l)):
#     if l[i]%2==0:
#         a.append(l[i])
#     else:
#         b.append(l[i])
# print(a)
# print(b)
#Create a list and remove duplicate elements without using set()
# l=[1, 2, 3, 2, 4, 1, 5]
# a=[]

# for i in l:
#     if i not in a:
#         a.append(i)
# print(a)
#find the index of an element
# l=[10,20,30,40,50]
# target=int(input("enter number:-"))
# for i in range(len(l)):
#     if l[i]==target:
#         print("Index:",i)
#         break
# else:
#     print("Element not found")
#swap first and last element
# l=[10,20,30,40,50]
# l[0],l[-1] = l[-1],l[0]    
# print(l)  
#Find Second Smallest Element
# l=[15,5,20,8,12,]
# second_smallest=float("inf")
# smallest=float("inf")
# for i in range(len(l)):
#     if l[i]<smallest:
#             smallest=l[i]
#     elif l[i]>smallest and l[i]<second_smallest:
#         second_smallest=l[i]
# print(second_smallest)
#multiply all elements
# l=[2,3,4,5]
# multiplication=1
# for i in range(len(l)):
#     multiplication=multiplication*l[i]
# print(multiplication)
#count number greater than given value
# l=[10,25,15,40,30]
# num=int(input("enter number:-"))
# count=0
# for i in range(len(l)):
#     if l[i]>num:
#         count+=1
# print(count)
#count the smaller than given number
# l=[10,25,15,40,30]
# num=int(input("enter number:-"))
# count=0
# for i in range(len(l)):
#     if l[i]<num:
#         count+=1
# print(count)
#Merge two list
# a=[1,2,3]
# b=[4,5,6]
# for i in range(len(b)):
#     a.append(b[i])
# print(a)
#another approach
# a.extend(b)
# print(a)
# l=[1,2,3,4,5,6,7,8]
# b=[]
# for i in range(len(l)):
#     if i%2 != 0:
#         b.append(l[i])
# print(b)
a='eat'
a.sort()
print(a)
