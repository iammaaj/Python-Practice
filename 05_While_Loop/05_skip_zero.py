# Given ages = [18, 0, 25, 30, 0, 45, 50], use continue to skip 0 and print only the valid ages.

ages = [18, 0, 25, 30, 0, 45, 50]

for i in ages:
    if i == 0:
        continue
    else:
        print(i)