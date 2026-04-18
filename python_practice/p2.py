#INHERITANCE

class company():
    def __init__(self,com_name):
        self.com_name = com_name
        
    def company_info(self):
        print(f"Company Name is {self.com_name}.")

class employee(company):
    def __init__(self,emp_name):
        self.emp_name = emp_name
        
    def emp_info(self):
        print(f"EmployeeName is {self.emp_name}.")
        
emp1 = employee('Yogesh')
emp1.emp_info()
emp1.company_info()
