#operators
#arithmetic operators
#(+,-,*,/,//,%,**)

a =30
b=20

print(a+b) #50
print(a-b) #10
print(a*b) #600
print(20/5)#4.0
print(int(20/5))#4
print(20//5)#4 #it will remove the values after decimal
print(5**2)#25 , this is for power operation
print(62//5)#12, #quotient
print(62%5)#2, #it will find reminder

# Q1 take inputs of principle rates and time and find out the simple interest (P*R*T/100)
principal =int(input("Enter the principal rate:"))
rate =float(input("enter the rate:"))
time = int(input("enter the time:"))

si = (principal*rate*time)/100

print(f"your simple interest is{si}")

#Q2 
principal =int(input("Enter the principal rate:"))
rate =float(input("enter the rate:"))
time = int(input("enter the time:"))

si = (principal*rate*time)/100
ci = (principal*(1+(rate/100)**time)) - principal
print(f"your compound interest is: {ci}and simple interest {si}")

#assignment operators
#()

a = 10#12
a += 20
a -= 30
a //= 2
a *= 2 

print(a)

