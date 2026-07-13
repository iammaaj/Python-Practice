# Given names = ['Ram', 'Shyam', 'Ram', 'Amit', 'Ram', 'Amit'], use a for loop and a dictionary to count how many times each name appears.

names = ['Ram', 'Shyam', 'Ram', 'Amit', 'Ram', 'Amit']

count = {}

for name in names:
    if name in count:
        count[name] +=1 
    else:
        count[name]= 1
           
print(count)