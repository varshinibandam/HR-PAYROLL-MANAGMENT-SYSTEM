from abc import ABC, abstractmethod
from flask import Flask, render_template, request, redirect, url_for
import json
import os

# Create Flask app
app = Flask(__name__)

# File to store employee data
EMPLOYEES_FILE = "employees.json"


# ============================================================
# ABSTRACTION: Abstract Employee class using ABC
# ============================================================
class Employee(ABC):
    """Abstract base class for all employees"""

    def __init__(self, emp_id, name, designation, emp_type,
                 basic_salary, hra, special_allowance,
                 pf, esi, professional_tax, insurance,
                 late_logins, full_day_leaves, half_day_leaves):
        # Encapsulation: Private attributes (start with __)
        self.__emp_id = emp_id
        self.__name = name
        self.__designation = designation
        self.__emp_type = emp_type
        self.__basic_salary = basic_salary
        self.__hra = hra
        self.__special_allowance = special_allowance
        self.__pf = pf
        self.__esi = esi
        self.__professional_tax = professional_tax
        self.__insurance = insurance
        self.__late_logins = late_logins
        self.__full_day_leaves = full_day_leaves
        self.__half_day_leaves = half_day_leaves

    # Getters (to read private attributes)
    def get_emp_id(self):
        return self.__emp_id

    def get_name(self):
        return self.__name

    def get_designation(self):
        return self.__designation

    def get_emp_type(self):
        return self.__emp_type

    def get_basic_salary(self):
        return self.__basic_salary

    def get_hra(self):
        return self.__hra

    def get_special_allowance(self):
        return self.__special_allowance

    def get_pf(self):
        return self.__pf

    def get_esi(self):
        return self.__esi

    def get_professional_tax(self):
        return self.__professional_tax

    def get_insurance(self):
        return self.__insurance

    def get_late_logins(self):
        return self.__late_logins

    def get_full_day_leaves(self):
        return self.__full_day_leaves

    def get_half_day_leaves(self):
        return self.__half_day_leaves

    # Setters (to modify private attributes)
    def set_name(self, name):
        self.__name = name

    def set_designation(self, designation):
        self.__designation = designation

    def set_basic_salary(self, basic_salary):
        self.__basic_salary = basic_salary

    def set_hra(self, hra):
        self.__hra = hra

    def set_special_allowance(self, special_allowance):
        self.__special_allowance = special_allowance

    def set_pf(self, pf):
        self.__pf = pf

    def set_esi(self, esi):
        self.__esi = esi

    def set_professional_tax(self, professional_tax):
        self.__professional_tax = professional_tax

    def set_insurance(self, insurance):
        self.__insurance = insurance

    def set_late_logins(self, late_logins):
        self.__late_logins = late_logins

    def set_full_day_leaves(self, full_day_leaves):
        self.__full_day_leaves = full_day_leaves

    def set_half_day_leaves(self, half_day_leaves):
        self.__half_day_leaves = half_day_leaves

    # Abstract method - must be implemented by child classes
    @abstractmethod
    def calculate_salary(self):
        pass

    # Convert employee object to dictionary for JSON storage
    def to_dict(self):
        return {
            "emp_id": self.__emp_id,
            "name": self.__name,
            "designation": self.__designation,
            "emp_type": self.__emp_type,
            "basic_salary": self.__basic_salary,
            "hra": self.__hra,
            "special_allowance": self.__special_allowance,
            "pf": self.__pf,
            "esi": self.__esi,
            "professional_tax": self.__professional_tax,
            "insurance": self.__insurance,
            "late_logins": self.__late_logins,
            "full_day_leaves": self.__full_day_leaves,
            "half_day_leaves": self.__half_day_leaves
        }


# ============================================================
# INHERITANCE: FullTimeEmployee inherits from Employee
# ============================================================
class FullTimeEmployee(Employee):
    """Full-time employee with standard earnings and deductions"""

    def __init__(self, emp_id, name, designation,
                 basic_salary, hra, special_allowance,
                 pf, esi, professional_tax, insurance,
                 late_logins, full_day_leaves, half_day_leaves):
        # Call parent constructor
        super().__init__(emp_id, name, designation, "Full-Time",
                         basic_salary, hra, special_allowance,
                         pf, esi, professional_tax, insurance,
                         late_logins, full_day_leaves, half_day_leaves)

    # POLYMORPHISM: Override calculate_salary for Full-Time
    def calculate_salary(self):
        # Earnings
        basic = self.get_basic_salary()
        hra = self.get_hra()
        special_allowance = self.get_special_allowance()

        gross_salary = basic + hra + special_allowance

        # Deductions
        pf = self.get_pf()
        esi = self.get_esi()
        professional_tax = self.get_professional_tax()
        insurance = self.get_insurance()
        late_login_deduction = self.__calculate_late_login_deduction()
        leave_deduction = self.__calculate_leave_deduction()

        total_deductions = (pf + esi + professional_tax + insurance +
                            late_login_deduction + leave_deduction)

        net_salary = gross_salary - total_deductions

        return {
            "basic": basic,
            "hra": hra,
            "special_allowance": special_allowance,
            "location_allowance": 0,  # Not applicable for Full-Time
            "gross_salary": gross_salary,
            "pf": pf,
            "esi": esi,
            "professional_tax": professional_tax,
            "insurance": insurance,
            "late_login_deduction": late_login_deduction,
            "leave_deduction": leave_deduction,
            "total_deductions": total_deductions,
            "net_salary": net_salary
        }

    # Private method for late login deduction
    def __calculate_late_login_deduction(self):
        late_logins = self.get_late_logins()
        if late_logins <= 2:
            return 0
        elif late_logins <= 5:
            return 300
        elif late_logins <= 8:
            return 600
        else:
            # For more than 8 late logins: Rs.600 + Rs.100 per extra login
            return 600 + (late_logins - 8) * 100

    # Private method for leave deduction
    def __calculate_leave_deduction(self):
        full_day = self.get_full_day_leaves()
        half_day = self.get_half_day_leaves()
        return (full_day * 300) + (half_day * 150)


# ============================================================
# INHERITANCE: ContractEmployee inherits from Employee
# ============================================================
class ContractEmployee(Employee):
    """Contract employee with location allowance"""

    def __init__(self, emp_id, name, designation,
                 basic_salary, hra, special_allowance, location_allowance,
                 pf, esi, professional_tax, insurance,
                 late_logins, full_day_leaves, half_day_leaves):
        # Call parent constructor
        super().__init__(emp_id, name, designation, "Contract",
                         basic_salary, hra, special_allowance,
                         pf, esi, professional_tax, insurance,
                         late_logins, full_day_leaves, half_day_leaves)
        # Encapsulation: Private attribute for location allowance
        self.__location_allowance = location_allowance

    # Getter for location allowance
    def get_location_allowance(self):
        return self.__location_allowance

    # Setter for location allowance
    def set_location_allowance(self, location_allowance):
        self.__location_allowance = location_allowance

    # POLYMORPHISM: Override calculate_salary for Contract
    def calculate_salary(self):
        # Earnings
        basic = self.get_basic_salary()
        hra = self.get_hra()
        special_allowance = self.get_special_allowance()
        location_allowance = self.__location_allowance

        gross_salary = basic + hra + special_allowance + location_allowance

        # Deductions (same as Full-Time)
        pf = self.get_pf()
        esi = self.get_esi()
        professional_tax = self.get_professional_tax()
        insurance = self.get_insurance()
        late_login_deduction = self.__calculate_late_login_deduction()
        leave_deduction = self.__calculate_leave_deduction()

        total_deductions = (pf + esi + professional_tax + insurance +
                            late_login_deduction + leave_deduction)

        net_salary = gross_salary - total_deductions

        return {
            "basic": basic,
            "hra": hra,
            "special_allowance": special_allowance,
            "location_allowance": location_allowance,
            "gross_salary": gross_salary,
            "pf": pf,
            "esi": esi,
            "professional_tax": professional_tax,
            "insurance": insurance,
            "late_login_deduction": late_login_deduction,
            "leave_deduction": leave_deduction,
            "total_deductions": total_deductions,
            "net_salary": net_salary
        }

    # Private method for late login deduction (same logic)
    def __calculate_late_login_deduction(self):
        late_logins = self.get_late_logins()
        if late_logins <= 2:
            return 0
        elif late_logins <= 5:
            return 300
        elif late_logins <= 8:
            return 600
        else:
            return 600 + (late_logins - 8) * 100

    # Private method for leave deduction (same logic)
    def __calculate_leave_deduction(self):
        full_day = self.get_full_day_leaves()
        half_day = self.get_half_day_leaves()
        return (full_day * 300) + (half_day * 150)

    # Override to_dict to include location_allowance
    def to_dict(self):
        data = super().to_dict()
        data["location_allowance"] = self.__location_allowance
        return data


# ============================================================
# DECORATORS: Functions for salary calculation decorators
# ============================================================
def late_login_decorator(func):
    """Decorator to add late login deduction info to salary calculation"""
    def wrapper(self):
        result = func(self)
        late_logins = self.get_late_logins()
        if late_logins <= 2:
            deduction = 0
            message = "No late login deduction"
        elif late_logins <= 5:
            deduction = 300
            message = f"Late login deduction: Rs.300 ({late_logins} late logins)"
        elif late_logins <= 8:
            deduction = 600
            message = f"Late login deduction: Rs.600 ({late_logins} late logins)"
        else:
            deduction = 600 + (late_logins - 8) * 100
            message = f"Late login deduction: Rs.{deduction} ({late_logins} late logins)"
        result["late_login_info"] = message
        return result
    return wrapper


def leave_decorator(func):
    """Decorator to add leave deduction info to salary calculation"""
    def wrapper(self):
        result = func(self)
        full_day = self.get_full_day_leaves()
        half_day = self.get_half_day_leaves()
        total_leave_deduction = (full_day * 300) + (half_day * 150)
        message = f"Leave deduction: Rs.{total_leave_deduction} ({full_day} full-day, {half_day} half-day leaves)"
        result["leave_info"] = message
        return result
    return wrapper


# ============================================================
# GENERATOR: Generator to yield employees one by one
# ============================================================
def employee_generator(employees_list):
    """Generator to iterate through employees one by one"""
    for emp in employees_list:
        yield emp


# ============================================================
# DATA STORAGE: JSON file operations
# ============================================================
def load_employees():
    """Load employees from JSON file"""
    if os.path.exists(EMPLOYEES_FILE):
        try:
            with open(EMPLOYEES_FILE, 'r') as file:
                data = json.load(file)
                employees = []
                for emp_data in data:
                    if emp_data["emp_type"] == "Full-Time":
                        emp = FullTimeEmployee(
                            emp_data["emp_id"],
                            emp_data["name"],
                            emp_data["designation"],
                            emp_data["basic_salary"],
                            emp_data["hra"],
                            emp_data["special_allowance"],
                            emp_data["pf"],
                            emp_data["esi"],
                            emp_data["professional_tax"],
                            emp_data["insurance"],
                            emp_data["late_logins"],
                            emp_data["full_day_leaves"],
                            emp_data["half_day_leaves"]
                        )
                    else:
                        emp = ContractEmployee(
                            emp_data["emp_id"],
                            emp_data["name"],
                            emp_data["designation"],
                            emp_data["basic_salary"],
                            emp_data["hra"],
                            emp_data["special_allowance"],
                            emp_data["location_allowance"],
                            emp_data["pf"],
                            emp_data["esi"],
                            emp_data["professional_tax"],
                            emp_data["insurance"],
                            emp_data["late_logins"],
                            emp_data["full_day_leaves"],
                            emp_data["half_day_leaves"]
                        )
                    employees.append(emp)
                return employees
        except Exception as e:
            print(f"Error loading employees: {e}")
            return []
    return []


def save_employees(employees):
    """Save employees to JSON file"""
    try:
        data = [emp.to_dict() for emp in employees]
        with open(EMPLOYEES_FILE, 'w') as file:
            json.dump(data, file, indent=4)
        return True
    except Exception as e:
        print(f"Error saving employees: {e}")
        return False


# ============================================================
# VALIDATION: Input validation functions
# ============================================================
def validate_employee_data(form_data):
    """Validate employee form data"""
    errors = []

    # Check required fields
    required_fields = ["emp_id", "name", "designation", "emp_type",
                       "basic_salary", "hra", "special_allowance",
                       "pf", "esi", "professional_tax", "insurance",
                       "late_logins", "full_day_leaves", "half_day_leaves"]

    for field in required_fields:
        if not form_data.get(field) or form_data.get(field).strip() == "":
            errors.append(f"{field} is required")

    # Check numeric values
    numeric_fields = ["basic_salary", "hra", "special_allowance",
                      "pf", "esi", "professional_tax", "insurance",
                      "late_logins", "full_day_leaves", "half_day_leaves"]

    for field in numeric_fields:
        try:
            value = float(form_data.get(field, 0))
            if value < 0:
                errors.append(f"{field} cannot be negative")
        except ValueError:
            errors.append(f"{field} must be a number")

    # Check location allowance for contract employees
    if form_data.get("emp_type") == "Contract":
        try:
            loc_allowance = float(form_data.get("location_allowance", 0))
            if loc_allowance < 0:
                errors.append("location_allowance cannot be negative")
        except ValueError:
            errors.append("location_allowance must be a number")

    return errors


# ============================================================
# FLASK ROUTES
# ============================================================

@app.route("/")
def index():
    """Page 1: Add Employee - index.html"""
    return render_template("index.html")


@app.route("/add_employee", methods=["POST"])
def add_employee():
    """Handle adding new employee"""
    form_data = request.form.to_dict()

    # Validate input
    errors = validate_employee_data(form_data)
    if errors:
        return render_template("index.html", errors=errors, form_data=form_data)

    # Load existing employees
    employees = load_employees()

    # Check duplicate ID
    emp_id = form_data["emp_id"]
    for emp in employees:
        if emp.get_emp_id() == emp_id:
            errors.append("Employee ID already exists")
            return render_template("index.html", errors=errors, form_data=form_data)

    # Create employee object
    try:
        if form_data["emp_type"] == "Full-Time":
            employee = FullTimeEmployee(
                emp_id,
                form_data["name"],
                form_data["designation"],
                float(form_data["basic_salary"]),
                float(form_data["hra"]),
                float(form_data["special_allowance"]),
                float(form_data["pf"]),
                float(form_data["esi"]),
                float(form_data["professional_tax"]),
                float(form_data["insurance"]),
                int(form_data["late_logins"]),
                int(form_data["full_day_leaves"]),
                int(form_data["half_day_leaves"])
            )
        else:
            employee = ContractEmployee(
                emp_id,
                form_data["name"],
                form_data["designation"],
                float(form_data["basic_salary"]),
                float(form_data["hra"]),
                float(form_data["special_allowance"]),
                float(form_data["location_allowance"]),
                float(form_data["pf"]),
                float(form_data["esi"]),
                float(form_data["professional_tax"]),
                float(form_data["insurance"]),
                int(form_data["late_logins"]),
                int(form_data["full_day_leaves"]),
                int(form_data["half_day_leaves"])
            )

        employees.append(employee)
        save_employees(employees)

        return redirect(url_for("employees_dashboard", success="Employee added successfully"))

    except Exception as e:
        errors.append(f"Error: {str(e)}")
        return render_template("index.html", errors=errors, form_data=form_data)


@app.route("/employees")
def employees_dashboard():
    """Page 2: Employee Dashboard - employees.html"""
    employees = load_employees()
    success = request.args.get("success")
    error = request.args.get("error")
    return render_template("employees.html", employees=employees, success=success, error=error)


@app.route("/search_employee", methods=["POST"])
def search_employee():
    """Search employee by ID"""
    emp_id = request.form.get("search_id", "").strip()
    employees = load_employees()

    if not emp_id:
        return redirect(url_for("employees_dashboard", error="Please enter Employee ID to search"))

    found_employees = []
    for emp in employees:
        if emp.get_emp_id() == emp_id:
            found_employees.append(emp)
            break

    if not found_employees:
        return redirect(url_for("employees_dashboard", error=f"Employee with ID '{emp_id}' not found"))

    return render_template("employees.html", employees=found_employees, search_id=emp_id)


@app.route("/update_employee/<emp_id>")
def update_employee_form(emp_id):
    """Show update form for employee"""
    employees = load_employees()
    employee = None
    for emp in employees:
        if emp.get_emp_id() == emp_id:
            employee = emp
            break

    if not employee:
        return redirect(url_for("employees_dashboard", error="Employee not found"))

    return render_template("index.html", employee=employee, is_update=True)


@app.route("/update_employee", methods=["POST"])
def update_employee():
    """Handle employee update"""
    form_data = request.form.to_dict()
    emp_id = form_data.get("emp_id")

    # Validate input
    errors = validate_employee_data(form_data)
    if errors:
        return render_template("index.html", errors=errors, form_data=form_data, is_update=True)

    employees = load_employees()

    for i, emp in enumerate(employees):
        if emp.get_emp_id() == emp_id:
            # Update employee details
            emp.set_name(form_data["name"])
            emp.set_designation(form_data["designation"])
            emp.set_basic_salary(float(form_data["basic_salary"]))
            emp.set_hra(float(form_data["hra"]))
            emp.set_special_allowance(float(form_data["special_allowance"]))
            emp.set_pf(float(form_data["pf"]))
            emp.set_esi(float(form_data["esi"]))
            emp.set_professional_tax(float(form_data["professional_tax"]))
            emp.set_insurance(float(form_data["insurance"]))
            emp.set_late_logins(int(form_data["late_logins"]))
            emp.set_full_day_leaves(int(form_data["full_day_leaves"]))
            emp.set_half_day_leaves(int(form_data["half_day_leaves"]))

            # Update location allowance for contract employees
            if form_data["emp_type"] == "Contract" and hasattr(emp, 'set_location_allowance'):
                emp.set_location_allowance(float(form_data["location_allowance"]))

            save_employees(employees)
            return redirect(url_for("employees_dashboard", success="Employee updated successfully"))

    return redirect(url_for("employees_dashboard", error="Employee not found"))


@app.route("/delete_employee/<emp_id>")
def delete_employee(emp_id):
    """Delete employee by ID"""
    employees = load_employees()
    employees = [emp for emp in employees if emp.get_emp_id() != emp_id]
    save_employees(employees)
    return redirect(url_for("employees_dashboard", success="Employee deleted successfully"))


@app.route("/calculate_salary/<emp_id>")
def calculate_salary(emp_id):
    """Calculate and show salary for employee"""
    employees = load_employees()
    employee = None
    for emp in employees:
        if emp.get_emp_id() == emp_id:
            employee = emp
            break

    if not employee:
        return redirect(url_for("employees_dashboard", error="Employee not found"))

    salary_details = employee.calculate_salary()
    return render_template("employees.html", employees=employees,
                           salary_employee=employee, salary_details=salary_details)


@app.route("/generate_payslip/<emp_id>")
def generate_payslip(emp_id):
    """Page 3: Generate Payslip - payslip.html"""
    employees = load_employees()
    employee = None
    for emp in employees:
        if emp.get_emp_id() == emp_id:
            employee = emp
            break

    if not employee:
        return redirect(url_for("employees_dashboard", error="Employee not found"))

    salary_details = employee.calculate_salary()
    from datetime import datetime
    salary_month = datetime.now().strftime("%B %Y")

    return render_template("payslip.html",
                           employee=employee,
                           salary_details=salary_details,
                           salary_month=salary_month)


# ============================================================
# MAIN: Run the application
# ============================================================
if __name__ == "__main__":
    # Create empty JSON file if it doesn't exist
    if not os.path.exists(EMPLOYEES_FILE):
        with open(EMPLOYEES_FILE, 'w') as f:
            json.dump([], f)

    # Run Flask app
    app.run(debug=True, port=5000)