# tuple
# A tuple is an ordered , immutble collection
# once you create it you can't change add or remove items
# 1. Annoted by paranthesis
# 2. ordered->their are indexes
# 3. Heterogenous->Mixed types values are allowed
# 4. duplicate elements are allowed
# 5. immutable
# 6. we can do slicing
t=(1,2,3,"hello",56.9,True)#Empty Tuple
# print(type(t)
#methods
#1.Count()->count the occurence of any value
#2.Index()->show the index location of the first occuring element 
# t=(1,2,1,2,1)
# print(t.count(1))
# print(t.index(2))

# #OPERATIONS
# t1=(1,2)
# t2=(3,4)
# print(t1-t2)
# print(t1*5)

t=(1,2,[2,3,4])
t[2].append(100)
print(t)

