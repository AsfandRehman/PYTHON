
# in python dictioaries are same like objects in javascript
# they are key value pairs
# they are mutable and unordered
# they can contain any data type as key and value
# they can be nested

marks = {
    "asfand": 90,
    "ali": 80,
    "sarah": 85,
    "john": 75,
}

print(marks["asfand"])
print(marks.items()) # give items in form of tuples
print(marks.keys())
print(marks.values())
a = marks.update({"asfand": 95})
print(marks)
b = marks.get("asfand")
print(b) # get value of key