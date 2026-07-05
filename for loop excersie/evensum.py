# Write a Python program to find sum of all even numbers between 1 to n.
n = int(input("Enter a Number :- "))

sum = 0

for i in range(n):
    if i%2==0:
        sum = sum+i

print("Sum of All Even Natural Number is :- ",sum)