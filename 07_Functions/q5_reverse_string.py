# Write a function to reverse a string.

name = input("Enter any String :- ")

def reverse(n):

    l = len(n)
    for i in range(l-1,-1,-1):
        print(n[i],end="")


reverse(name)