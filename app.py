from flask import Flask, render_template, request, jsonify
from employee import fullTimeEmployee, contractEmployee
from payroll import Payroll
from storage import save_employees, load_employees
from generators import employee_generator
from payslip_gen import generate_payslip

app = Flask(__name__)

# Load employees on startup
employees = load_employees()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/employees', methods=['GET'])
def get_employees():
    emp_list = []
    for emp in employees:
        emp_data = {
            'emp_id': emp.emp_id,
            'name': emp.name,
            'department': emp.department,
            'designation': emp.designation,
            'joiningdate': emp.joiningdate,
            'location': emp.location,
            'gross_salary': emp.salarycalc(),
            'emp_type': 'FullTime' if isinstance(emp, fullTimeEmployee) else 'Contract'
        }
        if isinstance(emp, contractEmployee):
            emp_data['location_allowance'] = emp.location_allowance
        emp_list.append(emp_data)
    return jsonify(emp_list)


@app.route('/api/employees/count', methods=['GET'])
def get_employee_count():
    fulltime = sum(1 for e in employees if isinstance(e, fullTimeEmployee))
    contract = sum(1 for e in employees if isinstance(e, contractEmployee))
    return jsonify({
        'total': len(employees),
        'fulltime': fulltime,
        'contract': contract
    })


@app.route('/api/employees', methods=['POST'])
def add_employee():
    global employees
    data = request.json

    # Check if employee ID already exists
    for emp in employees:
        if emp.emp_id == data['emp_id']:
            return jsonify({'success': False, 'message': 'Employee ID already exists!'}), 400

    try:
        if data['emp_type'] == 'FullTime':
            emp = fullTimeEmployee(
                data['emp_id'],
                data['name'],
                data['department'],
                data['designation'],
                data['joiningdate'],
                data['location'],
                float(data['basic']),
                float(data['hra']),
                float(data['special'])
            )
        elif data['emp_type'] == 'Contract':
            emp = contractEmployee(
                data['emp_id'],
                data['name'],
                data['department'],
                data['designation'],
                data['joiningdate'],
                data['location'],
                float(data['basic']),
                float(data['hra']),
                float(data['special']),
                float(data.get('location_allowance', 0))
            )
        else:
            return jsonify({'success': False, 'message': 'Invalid employee type!'}), 400

        employees.append(emp)
        save_employees(employees)
        return jsonify({'success': True, 'message': 'Employee added successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 400


@app.route('/api/employees/<emp_id>', methods=['GET'])
def get_employee(emp_id):
    for emp in employees:
        if emp.emp_id == emp_id:
            emp_data = {
                'emp_id': emp.emp_id,
                'name': emp.name,
                'department': emp.department,
                'designation': emp.designation,
                'joiningdate': emp.joiningdate,
                'location': emp.location,
                'gross_salary': emp.salarycalc(),
                'emp_type': 'FullTime' if isinstance(emp, fullTimeEmployee) else 'Contract'
            }
            if isinstance(emp, contractEmployee):
                emp_data['location_allowance'] = emp.location_allowance
            return jsonify(emp_data)
    return jsonify({'success': False, 'message': 'Employee not found!'}), 404


@app.route('/api/employees/<emp_id>', methods=['DELETE'])
def delete_employee(emp_id):
    global employees
    for i, emp in enumerate(employees):
        if emp.emp_id == emp_id:
            employees.pop(i)
            save_employees(employees)
            return jsonify({'success': True, 'message': 'Employee deleted successfully!'})
    return jsonify({'success': False, 'message': 'Employee not found!'}), 404


@app.route('/api/employees/<emp_id>', methods=['PUT'])
def update_employee(emp_id):
    global employees
    data = request.json
    for emp in employees:
        if emp.emp_id == emp_id:
            if 'name' in data:
                emp.name = data['name']
            if 'department' in data:
                emp.department = data['department']
            if 'designation' in data:
                emp.designation = data['designation']
            if 'location' in data:
                emp.location = data['location']
            save_employees(employees)
            return jsonify({'success': True, 'message': 'Employee updated successfully!'})
    return jsonify({'success': False, 'message': 'Employee not found!'}), 404


@app.route('/api/calculate-salary', methods=['POST'])
def calculate_salary():
    data = request.json
    emp_id = data.get('emp_id')
    working_days = int(data.get('working_days', 0))
    late_logins = int(data.get('late_logins', 0))
    lop_days = int(data.get('lop_days', 0))

    # Find employee
    emp = None
    for e in employees:
        if e.emp_id == emp_id:
            emp = e
            break

    if emp is None:
        return jsonify({'success': False, 'message': 'Employee not found!'}), 404

    try:
        payroll = Payroll(emp, working_days, late_logins, lop_days)
        result = payroll.calculate_net_salary()

        # Generate payslip
        generate_payslip(emp, result)

        # Read the generated payslip file
        with open(f'payslip_{emp_id}.txt', 'r') as f:
            payslip_content = f.read()

        return jsonify({
            'success': True,
            'result': result,
            'payslip': payslip_content
        })
    except ValueError as e:
        return jsonify({'success': False, 'message': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True, port=5000)