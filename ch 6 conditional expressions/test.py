def foo(x,num):
    def square(x):
        return x * x
    y = square
    return y(x) + num


x = lambda : 1; 
foo(x,10)
