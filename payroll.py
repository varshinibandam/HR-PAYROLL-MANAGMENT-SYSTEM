from decorators import late_login, leave_deduction


class Payroll:

    def __init__(self, employee, working_days,
                 late_logins=0, lop_days=0):
        if working_days <= 0:
            raise ValueError("Working days must be greater than zero")
        if late_logins < 0 or lop_days < 0:
            raise ValueError("Days cannot be negative")
        if lop_days > working_days:
            raise ValueError("LOP cannot exceed working days")
        self.employee = employee
        self.working_days = working_days
        self.late_logins = late_logins
        self.lop_days = lop_days
        self.late_deduction = 0
        self.leave_deduction = 0


    @leave_deduction
    @late_login
    def gross_salary(self):

        return self.employee.salarycalc()

    def calculate_net_salary(self):

        gross = self.gross_salary()

        total_deductions = (
            self.late_deduction +
            self.leave_deduction
        )

        net_salary = gross - total_deductions

        return {
            "gross_salary": gross,
            "late_deduction": self.late_deduction,
            "leave_deduction": self.leave_deduction,
            "total_deductions": total_deductions,
            "net_salary": net_salary
        }
