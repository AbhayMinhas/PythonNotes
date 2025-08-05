class a:
    def __init__(self):
        print("parent/base class")
class b(a):
    def __init__(self):#init is a initialisation constructor it will be called automatically other methods should be called explicitly or specifically
        a.__init__(self)
        print("child/Derived class")
obj=b()
# access specifiers public private and protected
""" do not uncomment this
class a:
    x=20 public 
    _y=10 protected,there is no protected in python implementation is like public
    __z=30 private"""
class a:
    __x=20
    def func(self): #if methods are private it cannot be accessible therefor we will always make it public but we can give variables as private
            print(self.__x)#private members are not accessible outside the class
obj=a()
obj.func()
#print(obj.__x)#a object has no attribute __x--> this is the error
class b:
    __x=20
    _y=30
    #member functions are the methods and data  members are the variables
    z=40
    def fun1(self):
        print(__x,_y,z)
obj1=b
print(obj1._y,obj1.z)#_y will work same as public

