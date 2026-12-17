from employee_management import Employee
import json

def showEmployeeDetails():
    try:
        with open("employees.json", "r") as file:
            employee_list = json.load(file)

            print("\n========== Employee Details ==========")

            for employee in employee_list:
                print(f"\nName: {employee['name']}")
                print(f"Role: {employee['role']}")
                print(f"Skills: {', '.join(employee['skills'])}")

            print("\n======================================")

    except FileNotFoundError:
        print("The file 'employees.json' does not exist.")

    except json.JSONDecodeError:
        print("Error decoding JSON data.")


def addEmployeeDetails(name, role, skills):
    new_employee = Employee(name, role, skills)

    try:
        try:
            with open("employees.json", "r") as file:
                employee_list = json.load(file)
        except FileNotFoundError:
            employee_list = []

        employee_list.append(new_employee.to_dict())

        with open("employees.json", "w") as file:
            json.dump(employee_list, file, indent=4)

    except Exception as e:
        print(f"An error occurred: {e}")

addEmployeeDetails("Alice Johnson", "Frontend Developer", ["HTML", "CSS", "JavaScript"])
showEmployeeDetails()
