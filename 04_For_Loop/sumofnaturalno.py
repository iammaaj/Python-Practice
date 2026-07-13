# Write a Python program to find sum of all natural numbers between 1 to n.

n = int(input("Enter a Number :- "))

sum = 0

for i in range(n):
    sum = sum+i

print('Sum of All Natural Number is :- ',sum)