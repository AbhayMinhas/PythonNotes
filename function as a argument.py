def square(x):
    x=x**2
    return x
def double(x):
    x=x*2
    return x
num=(int(input("num:")))
print("double, squaring the value:",square(double(num)))
#merging the concept of arbitrary args and using function as a argument
def compose(*functions):
    def inner(arg):
        for f in reversed(functions):
            arg=f(arg)
        return arg
    return inner
#define three functions
def square(x):
    return x**2
def increment(x):
    return x+1
def half(x):
    return x/2
#call with 3 functions
composed = compose(square,increment,half)#square(increment(half(x)))
print(composed(5))
composed=compose(square,increment)

print(composed(5))