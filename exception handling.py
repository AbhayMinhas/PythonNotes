'''marks={"rahul":50,"harsh":60,"suresh":70}
name=input('enter name:')
try:
    print("marks:",marks[name])
except KeyError:#except is general for all if we are not aware of the exception we can get 
    print("name {} not in list".format(name))#exception "name of exception": is for a specific error and it is recommended 
print('end of program')#sytatical error will not lead to exception as interpreter will not be able to execute it 
#EOF end of file 

a=[1,2,3]
try:
    print("second element",a[1])
    #throws error since there are only 3 elements in array
    print("Fourth element",a[3])

except IndexError or TypeError:
    print("an error occured")
except:#handling different kind of exception 
    print("an error occured ")
#except is mandatory with try ,there can be multiple  except in the try and except
#else and finally are optional
try:
    num1,num2=eval(input(('Enter two numbers,seperated by a comma')))
    result=num1/num2
    print("result is ",result)
except ZeroDivisionError:
    print("Division by zero")
except SyntaxError:
    print("Division")
except:
    print("something")
else:
    print("No exception")
finally:
    print("finally the input is detected")
try:
    fh=open("testfile","r")
    fh.write("this is my test file for exception handling!!")
except IOError:
    print('Error: can\'t find file or read data')
else:
    print("content written sucessfully")
#catch instead of exception in other languages 
#raise the exception within the code explictly 
# throw instead of raise in other languages '''
def checkage(age):
    if age <0:
        raise ValueError('age should be greater than or equal to  zero ')
    print("age is valid")

try:
    age=int(input('age:'))
    checkage(age)
except ValueError as err:#giving a alias name to ValueError
    print(err.args)#err is refering to the valueerror which is raising the exception and then it is fetching the info written 
finally:
    print("executed in any condition")

try:
    x=int(input("enter a number:"))
    if x not in range(1,101):
        raise Exception(x)
except KeyboardInterrupt:
    print("no value is given ")
except:
    print(x,"is out of allowed range")
else:
    print(x,"is within the allowed range")

