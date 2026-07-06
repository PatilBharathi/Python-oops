''' one child class can inherit multiple parent class'''

class person: #Parent class 1
    def person_info(self):
        print("Inside of person class")

class company: #Parent class 2
    def company_info(self):
        print("Inside of company class")

class employee(person,company): # child class
    def emp_info(self):
        print("Inside of employee class")

emp = employee()

print(emp.person_info())
print(emp.company_info())
print(emp.emp_info())