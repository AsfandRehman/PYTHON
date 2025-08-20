
a = int(input("Enter a number: "))

if (a >= 18):
    print("You are eligible to vote.")

elif (a < 0):
    print("Invalid input. Age cannot be negative.")

else:
    print("You are not eligible to vote.")


# here & operator is named as 'and' in Python
# else if is written as 'elif'
# || is named as 'or' in Python

b = "asfand is a good boy"
print("asfand" in b) # True

post = input("Enter a post: ")

if ("python".lower() in post.lower()):
    print("This post is about Python.")

else:
    print("This post is not about Python.")