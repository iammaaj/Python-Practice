    # Write a function to count the number of vowels in a string.

str = input("Enter a String :- ")
def voewl(str):

    v = 'aeiouAEIOU'
    count = 0

    for ch in range(0,len(str)):
        if str[ch] in v:
            count = count+1

    print(str,"Vowels are",count)


voewl(str)