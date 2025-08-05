#factorial with recursive function
def factorial(x):
    """this is a recursive function to find
    the factorial of an integer"""
    if x==1:
        return 1
    else:
        return(x*factorial(x-1))
num=3
print("the factorial of ",num,"is",factorial(num))
#fabbonacci series
def recur_fibo(n):
    if n<=1:
        return n
    else:
        return(recur_fibo(n-1)+recur_fibo(n-2))
nterms=15
if nterms<=0:
    print("please enter a positive integer")
else:
    print("Fiboncci sequence:")
    for i in range(nterms):
        print(recur_fibo(i))
# arithematic prigression
a+(n-1)d
a=int(input('enter the first number '))
n=int(input('number of terms'))
d=int(input("enter the common difference"))



