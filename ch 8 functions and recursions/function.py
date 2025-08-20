
def hello():
    print("Hello, World!")

hello()

# def is written in python instead of we write "function" in javascript.

def rem(l, word):
    n = []
    for item in l:
        if not(item == word):
            n.append(item.strip(word))
    return n

l = ["harry", "rohan", "shubam", "an"]
print(rem(l, "an"))