# #dictionary
# #annoted by {curly braces}
# #dictionary is combinations multiple keys:values
# """" 
# #d = { #} empty dictionay
# d={1:10,2:20}
# #print(d[1])"""
# #dictionary are mutable
# #dictionary are heterogenous
# #dictionary are ordered
# #In dictionary keys will always unique but values can be duplicated
# #creating new key and assigning value
# # agar hum direct loop run krte hai dictionary pe toh we will get keys
# # d={1:10,2:20,3:30,4:40}
# # for i in d:
# #     print(i,d[i])
# # methods in dictionary
# #keys
# d={1:10,2:20,3:30,4:40}
# print(d.keys())
# # values
# # will give all the values from dictionary
# d={1:10,2:20,3:30,4:40}
# print(d.values())
# #items
# # it will give both values and keys from the dictionary
# d={1:10,2:20,3:30,4:40}
# print(d.items())
# d={1:10,2:20,3:30,4:40}
# for key,values in d.items():
#     print(key,value)
# #.get()
# d={1:10,2:20,3:30,4:40}
# print(d.get(2,"not found"))
# #.pop()
# d.pop(3)
# print(d)

# a={"ravi":80,"devraj":23}
# b={"tnishq":100,"akarsh":101}
# a.update(b)
# print(a)

# #.len()
# d={1:10,2:20,3:30,4:40}
# print(len(d))

#questions
#print each keys
# d={"ravi":80,"rohan":33,"chirag":22,"devraj":100}
# print(d.keys())
# for i in d:
#     print(i)
# for key,value in d.items():
#     print(key)
#print sum all the marks
# d={"ravi":80,"rohan":33,"chirag":22,"devraj":100}
# total=0
# for key,value in d.items():#instead for i in d.values():
#     total+=value
# print(total)
# print student who score more than 80
# d={"ravi":80,"rohan":33,"chirag":22,"devraj":100}
# for name,marks in d.items():#instead for i in d.values():
#     if value>=80:
#         print(name)
# # find and print the student with highest marks with for loop only
# d={"ravi":80,"rohan":33,"chirag":22,"devraj":100}
# highest=0
# for name,marks in d.items():
#     if marks>highest:
#         highest=marks

# print(name)
# print(marks)

#create a dictionaruy of number and their square

# a={}
# for i in range(1,6):
#     a[i]=i*i
# print(a)
# add 5 bonus marks to every student
# d={"ravi":80,"rohan":33,"chirag":22,"devraj":100}
# for value in d:
#     d[value]=d[value]+5
# print(d)

#Questions
#create a dictionary
# student={'name':'Tanushri','age':'19','city':'Bhopal'}
# print(student)

#Access a value given a dictionary  print the value associated with the key'name'
# student={'name':'Tanushri','age':'19','city':'Bhopal'}
# print(student['name'])

#add a new key-value pair
# student={'name':'Tanushri','age':'19','city':'Bhopal'}
# student.update({'course':'Python'})
# print(student)
#another approach
# student['course']='Python'
# print(student)


# update a value
# student={'name':'Tanushri','age':19,'city':'Bhopal'}
# student.update({'age':18})
# print(student)

#delete a key
# student={'name':'Tanushri','age':19,'city':'Bhopal'}
# student.pop('city')
# print(student)

#check if a key exists
# student={'name':'Tanushri','age':19}
# if 'age' in student.keys():
#     print("key exists")
# else:
#     print("key does not exists")

#Print all the keys present in a dictionary using a loop
# student={'name':'Tanushri','age':19,'city':'Bhopal'}
# print(student.keys())
#Another approach
# for i in student:
#     print(i)

#Print all the values present in a dictionary using a loop.
# student={'name':'Tanushri','age':19,'city':'Bhopal'}
# print(student.values())
#Another approach
# for i in student:
#     print(student[i])

#Print all the values present in a dictionary using a loop.





