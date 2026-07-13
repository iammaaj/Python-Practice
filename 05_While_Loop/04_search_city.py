#Given cities = ['Delhi', 'Mumbai', 'Pune', 'Nagpur', 'Surat'], ask the user to enter a city name. If the city is found, print "City Found" and stop the loop using break. If not found, print "City Not Found" after checking all cities.

cities = ['Delhi', 'Mumbai', 'Pune', 'Nagpur', 'Surat']

c = input("Enter the Cities Names :- ")

for city in cities:
    if city == c:
        print("City Found")
        break
else:
    print("Not Found")


# Using Flag Method

cities = ['Delhi', 'Mumbai', 'Pune', 'Nagpur', 'Surat']

flag = False

user = input("Enter the Cities Names :- ")

for city in cities:
    if city == user:
        print("City Found")
        flag = True
        break

if not flag:
    print("City Not Found")