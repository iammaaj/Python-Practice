# Write a Python program to print the given star patterns.
# *
# * *
# * * *
# * * * *
# * * * * *

for i in range(1,6):
    for j in range(1,i+1):
        print("*",end=" ")
    print()
    