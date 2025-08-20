dic1 = {
    "a": 1,
    "b": 2,
}
dic2 = {
    "c": 3,
    "d": 4,
}
merge = dic1 | dic2  # Merging two dictionaries using the pipe operator
print(merge)  # Output: {'a': 1, 'b': 2, 'c': 3, 'd': 4}