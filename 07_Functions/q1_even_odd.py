# Write a function that checks whether a number is even or odd.

num = int(input("Enter a Number :- "))

def even_odd(no):

    if no%2==0:
        print("Number is Even")
    else:
        print("Number is Odd")

even_odd(num)
