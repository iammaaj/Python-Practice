# Write a function to check whether a string is a palindrome or not.

str = input("Enter a Any String : ")

def palindrome(str):
    x = str
    l = len(x)
    p = ""

    for i in range(l-1,-1,-1):
         p = p + x[i]


    if p == str:
        print("String is Palindrome")
    else:
        print("string is Not palindrome")

palindrome(str)