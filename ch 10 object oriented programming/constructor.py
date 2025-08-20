class Employee:
    company = "google"  # class variable
    def _init_(self, name, salary, language): #dunder(_int_) method is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("i am creating an object")

programmer = Employee("asfand", 140000, "javascript")
print(programmer.name, programmer.salary, programmer.company)