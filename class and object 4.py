#polymorphism
#method over loading
class student:
    def method(self,name=None,wish=None):
        print(name,wish)
obj=student()
obj.method()
obj.method('ram')
obj.method("ram","good morning")
class parent():
    def method1(self):
        print("parent")
class child(parent):#derived class / child class
    def method2(self):
        print("child")
    def method3(self):
        print("child ka biscuit")
obj1=child()
obj1.method1()
obj1.method2()#with the object of the derived class we can call object of the parent class as well as  derived class
#but object of  parent class can only acess the elements of the base class , not the derived
class child_ka_child(child):
    def method3(self):
        print("child ka child")
obj2=child_ka_child()
obj2.method1()
obj2.method2()
#obj2.method3()
#multilevel inheritence
#class abc(mnp,xyz):
obj2.method3()
"""method overriding, if the name of the object is same in two of the 
classes in inheritence (either parent or the child) if we call the method then the method which is (closest) in the
same class of object """
#hierarichal inheritence
class superclass:
    x=3
class subclass1(superclass):
    pass
class subclass2(superclass):
    pass
class subclass3(superclass):
    pass
#all the sub classes can acess the base class elements
a=subclass1()
b=subclass2()
c=subclass3()
print(a.x,b.x,c.x)
#the child class can access the variable of parent class by writing ---> parentClass.NameOfVariable
"""also self.VariableName way can also be used as variable
 is a part of parent class but it is avoided as the same variable could be in the child class and
 self.VariableName will take the variable of the child class"""
#self will executing the current instance of the class
"""obj=child() then obj.ObjectOfParent() it will still take the
 variable of child class( if same variable is present in both classes(child and parent) ) as the instance is of child 
 class"""



#multiple inheritence


