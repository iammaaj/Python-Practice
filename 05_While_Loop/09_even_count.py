# Given numbers = [2, 4, 6, 8, 10], count how many even numbers are present in the list and print the result.

numbers = [2, 4, 6, 8, 10]

even = []
cout = 0
for i in numbers:
    if i%2==0:
        even.append(i)
        cout+=1
       
print("Total even numbers:",cout)
print(even)