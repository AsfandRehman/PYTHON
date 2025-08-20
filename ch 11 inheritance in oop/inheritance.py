
class Employee:  #base class
    company = "Technosoft"
    def show(self):
        print(f"the name of the employee is: {self.name} and the salary is: {self.salary}")
        
class Programmer(Employee):  #derived class
    company = "Zsideo"
    def showLanguage(self):
        print(f"the name of the employee is: {self.name} and the programming language is: {self.language}")


a = Employee()
b = Programmer()
print(a.company, b.company)