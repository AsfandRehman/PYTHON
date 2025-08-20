l = [1, 2, 3, 4, 5]

square = lambda x: x * x

# # Using map to apply the square function to each element in the list
squared_list = map(square, l)
print(list(squared_list))  # Output: [1, 4, 9, 16, 25]


# filter example 
def iseven(n):
    if (n%2 == 0):
        return True
    return False

# Using filter to get only even numbers from the list
evenNum = filter(iseven, l)
print(list(evenNum))

from functools import reduce

# Using reduce to sum all elements in the list
def add(x, y):
    return x + y

sum_of_elements = reduce(add, l)
print(sum_of_elements)  # Output: 15 # sum it by 1+2 first then 3+3, 6+4, 10+5 = 15