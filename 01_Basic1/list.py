#Indexing and Slicing  Assesment

p = 'I love my India'

print(p[7:9],p[10:])
print(p[0:6],p[3:6],p[2:9])
print(p[7:])


# List Exercise Practice 

f = ['apple','banana','mango']

f.append('orange')
print(f)
f.remove('banana')
print(f)
print(f.pop())
print(len(f))

num = [10,20,30,40,50]
print(num[0])
print(num[4])
a = len(num)//2
print(num[a])

color = ["Red","Green","Blue"]

color.append("Yellow")
print(color)

color.remove('Green')
print(color)


#Exercise 3:
# # Reverse the list:
nums = [1, 2, 3, 4, 5]

nums.reverse()
print(nums)

# # with slicing 

print(nums[::-1])


