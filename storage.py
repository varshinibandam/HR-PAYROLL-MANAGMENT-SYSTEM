import json
from employee import fullTimeEmployee, contractEmployee

FILE_NAME = "employees.json"


def save_employees(employees):

    employee_data = []

    for emp in employees:

        data = {
            "emp_id": emp.emp_id,
            "name": emp.name,
            "department": emp.department,
            "designation": emp.designation,
            "joiningdate": emp.joiningdate,
            "location": emp.location
        }

        if isinstance(emp, fullTimeEmployee):

            data["emp_type"] = "FullTime"
            data["basic"] = emp.basic
            data["hra"] = emp.hra
            data["special"] = emp.special

        elif isinstance(emp, contractEmployee):

            data["emp_type"] = "Contract"
            data["basic"] = emp.basic
            data["hra"] = emp.hra
            data["special"] = emp.special
            data["location_allowance"] = emp.location_allowance

        employee_data.append(data)

    with open(FILE_NAME, "w") as file:

        json.dump(employee_data, file, indent=4)

    print("Employee data saved successfully!")


def load_employees():

    try:

        with open(FILE_NAME, "r") as file:
            employee_data = json.load(file)

    except FileNotFoundError:
        return []

    employees = []

    for data in employee_data:

        if data["emp_type"] == "FullTime":

            emp = fullTimeEmployee(
                data["emp_id"],
                data["name"],
                data["department"],
                data["designation"],
                data["joiningdate"],
                data["location"],
                data["basic"],
                data["hra"],
                data["special"]
            )

        elif data["emp_type"] == "Contract":

            emp = contractEmployee(
                data["emp_id"],
                data["name"],
                data["department"],
                data["designation"],
                data["joiningdate"],
                data["location"],
                data["basic"],
                data["hra"],
                data["special"],
                data["location_allowance"]
            )

        else:
            continue

        employees.append(emp)

    return employees
