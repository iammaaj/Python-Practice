# Given a list of employee dictionaries, print the names of employees whose salary is 30000

employees = [
    {"name": "Amit", "salary": 25000},
    {"name": "Neha", "salary": 30000},
    {"name": "Rahul", "salary": 45000}
]

for emp in employees:
    if emp['salary'] >=30000:
        print(emp['name'])
        