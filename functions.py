#function provide better modularity for applications(part of a bigger entity or program)
#erp: enterprise resource  managemant
#def is for defining a function
#without arguments function creation
#it is reusable
def add():
    num1 =int(input("enter the first Num"))
    num2 =int(input("enter the first Num"))
    print('sum of two number is:',num1+num2)
add()#function call
#functions with arguments
#print(bin(10)) for getting binary value of 10
def add(a,b):
    print("sum of two numbers",num1+num2)
num1=int(input("num1"))
num2=int(input("num2"))
add(num1,num2)# name of the arguments need not to be same
#function returning a value
def multiplication():
    num1=int(input('enter num1'))
    num2=int(input('enter num2'))
    c=num1*num2
    return c
a=multiplication()
print(a)
#returning multiple values
def multi():
    a=int(input("enter num1"))
    b=int(input('enter num2'))
    m=a*b
    s=a+b
    n=a-b
    return m,s,n
a,b,c=multi()
print("sum",b,"sub",c,'mult',a)
#we can read the comments in docstring
a=10#a is in global and below function will take it as the value of 'a' inside the function ,
def abc():
    """this is a comment inside the function, this is a none return value function"""
    #a=20 if it will have value in local then it will not print a as 20 it will go for local one not global one .
    print(a)
    return
print(abc())
print(abc.__doc__)
"""parameters are when you define a function def sum(a,b),here parameter are a,b ,,,, and arguments 
are local to the particular function , arguments are given by user when we call a  function like sum(a,b)  """
# problem ques
def say(s):
    great='hello'
    for i in s:
        print("hello",i)
l1=['ram','mahesh','vasudha','uma']
say(l1)
#positional argument
def display(name,age):
    print("name",name,"age",age)
display('j',25)
display(40,"s")
display("john",6)
display(age=34,name="abc")#keyword arguments , mapping of the arguments will be done accordingly as the values are assigned previously by the user
#default argumined def add(a,b,c=10): we should assign default arguments from the right most parameter
#global func
b=20
def tech():
    global b
    b=30
    print(b)
tech()
print(b)




