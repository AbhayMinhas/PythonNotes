#use (*) before the arbitrary arg
def mysum(*args):
    sum1=0
    for i in args:
        sum1=sum1+i
    return(sum1)
print(mysum(1,2,3,4,5,6,7))
print(mysum(1,2))
print(mysum(1,2,3))
def large(*args):
    print(max(args))
large(1,2,3,4,5,8,11)
#anonymous function or a lambda function0, function without a name, way of defining(lambda argument:expression)
tax=lambda salary:salary*20/100
salary=int(input("please enter your salary"))
print("tax to be paid is ",tax(salary))
x=lambda a,b:a*b
print(x(5,6))
#map function let you iterate or pass the arguments one by one without the use of loops
"""map function, if we do not write list before map it will be stored in the memory and the location will be displayed , 
but if we remove map only then the function will be executed and there will be displayed a list in which function in a 
particular location as a first element,and location of the
list as second element"""
def squares(x):
    return(x**2)
list1=[1,2,3,4,5]
#usinf squares function inside a map function
print(list(map(squares,list1)))
#using lambda func inside a map function
print(list(map(lambda x:x**2,list1)))
#using list comprehension to get equivalent behaviour as a map
print([x**2 for x in list1])
#whenever in a function we use the return statement to return a value it is known as a fruitful function
#slide 16 unit 3 L4,5,6
def largest_in_three(a,b,c):
   if a>b and a<c:
    return a
   elif b>a and b >c:
    return b
   else:
    return c
a=int(input("a:"))
b=int(input("b:"))
c=int(input("c:"))
print("largest of the three numbers",largest_in_three(a,b,c))
#filter function
#function composition:it combines function in a way that the return value of each function is passed as an argument of the function ie f1(f2(x))

