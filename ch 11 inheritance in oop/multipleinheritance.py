
class Employee:  #base class
    company = "Technosoft"
    name = "Default Name"
    def show(self):
        print(f"the name of the employee is: {self.name} and the salary is: {self.company}")

class Coder:  #base class
    language = "Python"
    def Printlanguage(self):
        print(f"out of all languages here is your language: {self.language}")
        
class Programmer(Employee, Coder):  #derived class
    company = "Zsideo"
    def showLanguage(self):
        print(f"the company of the employee is: {self.company} and the programming language is: {self.language}")


a = Employee()
b = Programmer()
b.show()
b.Printlanguage()
b.showLanguage()