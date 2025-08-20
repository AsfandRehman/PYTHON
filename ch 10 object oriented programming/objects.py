
class Employee:
    language = "python"
    salary = "1000"

    def _int_(self, name, salary, language): #dunder(_int_) method is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("i am creating an object")

    def getInfo(self):
        print(f"the language is {self.language}. and the name is {self.name}")

    @staticmethod
    def greet():
        print("good morning")

harry = Employee("asfand", 140000, "javascript")
print(harry.name, harry.salary)

# rohan = employee()