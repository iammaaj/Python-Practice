#Given a list numbers = [5, 10, 15, 20, 25], use a for loop to calculate and print the total sum of all numbers. Do not use sum().

numbers = [5, 10, 15, 20, 25]

sum = 0
for i in numbers:
    sum = sum + i

print("Sum of All Numbers present in List is :- ",sum)