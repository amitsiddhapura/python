
class Employee:
    def __init__(self, f_name, l_name):
        self.f_name = f_name
        self.l_name = l_name

class SalaryEmployee(Employee):

    def __init__(self, f_name, l_name, salary):
        super().__init__(f_name, l_name)
        self.salary = salary

    def calculatepayCheck(self):
        return self.salary / 52
    
class CommisionEmployee(SalaryEmployee):
    def __init__(self, f_name, l_name, salary, sales_no, commision_rate):
        super().__init__(f_name, l_name, salary)
        self.sales_no = sales_no
        self.commision_rate = commision_rate

    def calculatepayCheck(self):
        weeklysalary = super().calculatepayCheck()
        commision = self.sales_no * self.commision_rate
        return weeklysalary + commision
    
class HourlyEmployee(Employee):
    def __init__(self, f_name, l_name, no_of_hours, hourly_rate):
        super().__init__(f_name, l_name)
        self.no_of_hours = no_of_hours
        self.hourly_rate = hourly_rate

    def calculatepayCheck(self):
        return self.no_of_hours * self.hourly_rate