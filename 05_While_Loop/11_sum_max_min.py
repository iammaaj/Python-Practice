    # Given numbers = [10, 20, 30, 40, 50, 60], use loops to find the sum, largest number, and smallest number without using sum(), max(), or min().

numbers = [10, 20, 30, 40, 50, 60]

# find sum
total = 0

# Largest Number
largest = numbers[0]

# Smallest Number

smallest = numbers[0]

for i in numbers:
    total +=i

    if i > largest:
        largest = i

    if i < smallest:
        smallest = i


print("Total :- ",total)
print("Largest Number:- ",largest)
print("Smallest Number:- ",smallest)