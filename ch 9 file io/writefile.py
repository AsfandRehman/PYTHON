
a = "we live in a world of code"

b = open("newfile.txt", "w") # w for write mode, a for add something at end of file

b.write(a)
b.close()

f = open("asfand.txt")
data = f.readlines() # readlines() reads all lines in a file and returns a list of lines
print(data)
f.close()


# with used shortly 
with open("newfile.txt") as f:
    print(f.read())  # same function as up