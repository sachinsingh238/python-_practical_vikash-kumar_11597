# Name: Vikash Kumar
# Roll Number / ERP: RU-25-11597
# Unit: 3
# Question Number: 3.2


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<8} {self.name:<15} "
                f"{self.department:<12} Rs. {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E101", "Aman", "IT", 30000, 5000, 3000, 2000),
    PartTimeEmployee("E102", "Riya", "Support", 250, 60),
    Intern("E103", "Vikash", "AI/ML", 10000, 0.90)
]

print("MONTHLY PAYROLL REPORT")
print("-" * 65)
total = 0
for employee in employees:
    print(employee.display_info())
    total += employee.calculate_salary()

print("-" * 65)
print(f"Total monthly expenditure: Rs. {total:.2f}")
