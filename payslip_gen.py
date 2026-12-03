
# def generate_payslip(emp, result):

#     print("\n")
#     print("=" * 45)
#     print("             EMPLOYEE PAYSLIP")
#     print("=" * 45)

#     print("Employee ID       :", emp.emp_id)
#     print("Employee Name     :", emp.name)
#     print("Department        :", emp.department)
#     print("Designation       :", emp.designation)
#     print("Joining Date      :", emp.joiningdate)
#     print("Location          :", emp.location)

#     print("-" * 45)

#     print("Gross Salary      :", round(result["gross_salary"], 2))

#     print("Late Deduction    :", round(result["late_deduction"], 2))

#     print("LOP Deduction     :", round(result["leave_deduction"], 2))

#     print("Total Deductions  :", round(result["total_deductions"], 2))

#     print("-" * 45)

#     print("NET SALARY        :", round(result["net_salary"], 2))

#     print("=" * 45)
#     print("          End of Payslip")
#     print("=" * 45)

def generate_payslip(emp, result):

    slip = f"""
=============================================
              EMPLOYEE PAYSLIP
=============================================

Employee ID       : {emp.emp_id}
Employee Name     : {emp.name}
Department        : {emp.department}
Designation       : {emp.designation}
Joining Date      : {emp.joiningdate}
Location          : {emp.location}

---------------------------------------------
                 SALARY DETAILS
---------------------------------------------

Gross Salary      : Rs. {result["gross_salary"]:.2f}

Late Deduction    : Rs. {result["late_deduction"]:.2f}

LOP Deduction     : Rs. {result["leave_deduction"]:.2f}

Total Deductions  : Rs. {result["total_deductions"]:.2f}

---------------------------------------------

NET SALARY        : Rs. {result["net_salary"]:.2f}

=============================================
              END OF PAYSLIP
=============================================
"""

    print(slip)

    filename = f"payslip_{emp.emp_id}.txt"

    with open(filename, "w") as file:
        file.write(slip)

    print("Payslip saved successfully!")
