# a = {
#     1:100,
#     2:200,
#     3:300
# }

# print(a)

# student = {
#     "name" : "Smith",
#     "age"  : 22,
#     "grade" : 'A'
# }
# print(student)
# print(student['age'])

# student['city'] = 'Pune'
# print(student)

# # print(student.get('name'))

# x = student.items()
# print(x)

# a = student.keys()
# print(a)

# z = student.values()
# print(z)

# student.update({'age':25})
# print(student)

name = input("Enter a Name")
age = int(input("Enter a Age"))
city = input("Enter Your City")

s = {
    "Name" : name,
    "Age"  : age,
    "City" : city
}

print(s)


