
class Employee:
    a = 1

class Coder(Employee):
    b = 2

class Programmer(Coder):
    c = 3


d = Programmer()
print(d.a, d.b, d.c)