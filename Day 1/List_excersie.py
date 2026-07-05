# 1. Write a Python program to sum all the items in a list.


num = [1,2,3,4,5,6,7,8,9]
total = 0

for i in num:
    total=total+i

print("Sum of All Items in the List is :- ",total)

# With Other Method using sum function

print('Sum is : ',sum(num))

# 2. Write a Python program to get the largest number from a list

list1 = [10,30,50,40,85,90,94,95]

lar = list1[0]

for i in list1:
    if i < lar:
        lar = i

print("largest Value in List :- ",lar)

# With Other Mehtod using max function

print("largest Number in List is :- ",max(list1))

# 3. Write a Python program to get a list, sorted in increasing order by the last
        # element in each tuple from a given list of non-empty tuples.
        # Sample List : [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]
        # Expected Result : [(2, 1), (1, 2), (2, 3), (4, 4), (2, 5)]

List = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]

List.sort(key=lambda x:x[-1])
print(List)


# 4. Write a Python program to remove duplicates from a list

n = [1,2,1,3,4,5,5,2,6,6]

n1 = []

for i in n:
    if i not in n1:
        n1.append(i)

print(n1)






