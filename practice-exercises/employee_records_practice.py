# Exception handling concepts practice
try:
    print(10 / 0)
except ZeroDivisionError:
    print("You cannot divide by zero.")

try:
    x = int(input("Please enter a number: "))
except ValueError:
    print("That's not a valid number.")

def validate_salary(salary):
    if salary < 0:
        raise ValueError("Salary cannot be negative.")
    return salary

# File handling concepts practice
employee_names = ['Alice', 'Bob', 'Charlie']

with open('employees.txt', 'w') as file:
    for name in employee_names:
        file.write(name + '\n')

with open('employees.txt', 'r') as file:
    for name in file:
        print(name.strip())

with open('employees.txt', 'a') as file:
    file.write('David\n')

with open('employees.txt', 'r') as file:
    try:
        count = 0
        for name in file:
            count += 1
        print(f'Total employees: {count}')
    except FileNotFoundError:
        print("The file 'employees.txt' does not exist.")

# JSON handling concepts practice
import json

employee_data = {
    "name": "Alice",
    "role": "Frontend Developer",
    "skills": ["HTML", "CSS", "JavaScript"]
}

json_string = json.dumps(employee_data, indent=4)
print(json_string)

python_obj = json.loads(json_string)
print(python_obj)

employee_list = [
    {
        "name": "Alice",
        "role": "Frontend Developer",
        "skills": ["HTML", "CSS", "JavaScript"]
    },
    {
        "name": "Bob",
        "role": "Backend Developer",
        "skills": ["Python", "Django", "Flask"]
    },
    {
        "name": "Charlie",
        "role": "Data Scientist",
        "skills": ["Python", "Pandas", "NumPy"]
    }
]

with open('employees.json', 'w') as file:
    json.dump(employee_list, file, indent=4)

with open('employees.json', 'r') as file:
    try:
        employee_list = json.load(file)
        for employee in employee_list:
            print(f"Name: {employee['name']}, Role: {employee['role']}, Skills: {', '.join(employee['skills'])}")
    except FileNotFoundError:
        print("The file 'employees.json' does not exist.")