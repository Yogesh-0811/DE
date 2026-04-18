class employee:
    
    company_name = 'XYZ'
    
    def __init__(self,emp_name,dept_name):
        self.emp_name = emp_name
        self.dept_name = dept_name
        
    def changes(self,new_company):
        employee.company_name = new_company
        
    #Setter
    def changeinfo(self,new_empname,new_deptname):
        self.emp_name = new_empname
        self.dept_name = new_deptname
        
    @classmethod
    def changesInClass(cls,new_company):
        cls.company_name = new_company
        
    #Getter
    @property
    def info(self):
        return f"Employee {self.emp_name} works for {self.dept_name} in {self.company_name}."
        
    @info.setter
    def info(self,values):
        self.emp_name = values[0]
        self.dept_name = values[1]
    
    @staticmethod
    def addition(x,y):
        print(x+y)
        
emp1 = employee('Yogesh','CS')
emp1.info = ['me','no']
print(emp1.info)

