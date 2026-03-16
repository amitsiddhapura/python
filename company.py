from employee import HourlyEmployee, CommisionEmployee, SalaryEmployee

class Company:
    def __init__(self):
        self.employees = []

    def addEmployee(self, newEmployee):
        self.employees.append(newEmployee)

    def displayEmployees(self):
        for i in self.employees:
            print("first name:", i.f_name, "last name:", i.l_name)
        print("------------------------------------------")

    def payWeeklySalary(self):
        for i in self.employees:
            print(f"paying weekly salary ${i.calculatepayCheck():,.2f} for employee {i.f_name} {i.l_name}")

def main():
    company = Company()

    employee1 = SalaryEmployee("Amit", "Sid", 50000)
    company.addEmployee(employee1)
    employee2 = CommisionEmployee("Dhyan", "Sid", 40000, 5, 200)
    company.addEmployee(employee2)
    employee3 = HourlyEmployee("Sneha", "Sid", 40, 25)
    company.addEmployee(employee3)

    company.displayEmployees()
    company.payWeeklySalary()

main()