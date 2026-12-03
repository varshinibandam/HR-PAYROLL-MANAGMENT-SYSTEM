def late_login(func):
    def wrapper(self):
        gross = func(self)
        late_count = self.late_logins
        penalty_days = late_count // 3
        per_day_salary = gross / self.working_days
        late_deduction = (
            penalty_days * per_day_salary / 2
        )
        self.late_deduction = late_deduction
        return gross
    return wrapper

def leave_deduction(func):
    def wrapper(self):
        gross = func(self)
        lop_days = self.lop_days
        per_day_salary = gross / self.working_days
        leave_amount = lop_days * per_day_salary
        self.leave_deduction = leave_amount
        return gross
    return wrapper
