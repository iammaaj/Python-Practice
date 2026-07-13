# Write a function to find the largest among three numbers.

num1 = int(input("Enter First Number :- "))
num2 = int(input("Enter Second Number :- "))
num3 = int(input("Enter Third Number :- "))

def lar_three_num(no1,no2,no3):
    if  no1 > no2 and no1 > no3:
        return 'Num1 is Greater'
    elif  no2 > no1 and no2 > no3:
        return 'Num2 is Greater'
    else:
        return 'Num3 is Greater'


res =lar_three_num(num1,num2,num3)
print(res)