# Write a function to calculate the factorial of a number.

n = int(input("Enter a Number :- "))

def factorial(num):
    result = 1

    for i in range(1,num+1):
        result = result * i 

    print("Factorial is :- ",result)



factorial(n)

