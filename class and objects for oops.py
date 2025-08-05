'''#a class is a blueprint or a design that defines the variables and the methods common to all objects of a certain kind
the data stored in its variable is known as the attriubtes or the fields
the code that can access this data to give the necessary output are call as methods or functions

'''
#empty class not having any attributes and methods
class car:#empty class
    pass
#any variable name
# #object of the class
obj =car() #object created
#create the variable / attributes of class
obj.name="bugati"
obj.color="blue"

print(obj.name,obj.color)
#class attributes of the class while defining it
'''class student:
    name="abhi"#name=""empty value or we can give a specific value  or None as a value
    rno =22
obj=student()
print(obj.name,obj.rno)
obj2=student()
print(obj2.name,obj.rno)'''


#class attributes of the class while defining it
# method is a function
'''class student:
    name=None#name=""empty value or we can give a specific value  or None as a value
    rno =None
obj=student()
name=input("enter name")
obj.name=name
rollno=int(input("roll no "))
obj.rno=rollno
print(obj.name,obj.rno)'''
class student:
    name=None#name=""empty value or we can give a specific value  or None as a value
    rno =None#attributes are also called as data members and method are also called member function
    def studentdetail(self):#self referential point this method of the class the attribute of the class('this' is used in c++ in place of self)
        name="abhi"
        rno=22
        return(name,rno)
obj=student()#it is an instance of a class
print(obj.studentdetail())
'''#create a class book the attributes of the class are isbn(internation standard book number), title, author, no of pages ,
publisher and then we have method 
book details where we will take input from  the user for 3 books'''
class book :
    isbn =""
    title = ""
    author = ""
    nopages =""
    publisher = ""
    def bookinput(self):
        isbn=input("isbn")
        title=input("title")
        author=input("author")
        nopages=input("no of pages")
        publisher=input("publisher")
        return(isbn,title,author,nopages,publisher)
obj=book()
for i in range(3):
    print(obj.bookinput())
#encapsulation is wraping up of data, wraping up of data in class in form of method and attributes
#prev one will be example of private
#acess modifiers(specifiers) : public protected private
#by default the class is public
#protected in inheritence the child class can acess the elements of the base class