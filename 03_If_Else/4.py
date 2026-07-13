# Write a Python program to check whether a number is divisible by 5 and 11 or not.

a = int(input("Enter a First Number :- "))

if a % 5 == 0 and a % 11 == 0:
    print(a," Divisible by both 5 and 11")
else:
    print(a," not Divisible by both 5 and 11")