
# for i in range(1, 11):
#     print(i)

# a = 0
# for i in range(100):
#     if(i == 50):
#         break # it exits the loop here
#     print(i)

# b = 0
# for i in range(100):
#     if(i == 50):
#         continue # it skips the 50 value here and continues the loop
#     print(i)


# c = input("enter a number:")
# for i in range(1, 11):
#     d = i * int(c)
#     print(d)

n = int(input("enter a number:"))
for i in range(1, n + 1):
    print(" " * (n - i), end="")
    print("*" * (2*i-1), end="")
    print("")