# Given a list of student dictionaries, use continue to skip students whose result is "fail" and print only the students who passed.

students = [
    {"name": "Amit", "result": "pass"},
    {"name": "Neha", "result": "fail"},
    {"name": "Rahul", "result": "pass"}
]

for stud in students:
    if stud['result'] == 'fail':
        continue
    else:
        print(stud['name'])