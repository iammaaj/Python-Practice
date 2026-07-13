# 19_positive_numbers.py
# Given numbers = [-5, 10, -2, 20, 0, 15, -8], use list comprehension to create a list containing only positive numbers.

numbers = [-5, 10, -2, 20, 0, 15, -8]

print([num for num in numbers if num>=0])