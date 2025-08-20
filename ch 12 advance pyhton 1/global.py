a = 89
def fun():
    global a # Declare 'a' as global to modify it
    a = 3
    print(a)

fun()
print(a)