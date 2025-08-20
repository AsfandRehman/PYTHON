
# set is a dictionary with elements 
a = {1, 2, 3, 4, 5, 3, 3}  # does not print duplicates
print(a)
a.add(6)  
print(a)

s = set()
s.add(20)
s.add(20.0)
s.add("20")
print(len(s))