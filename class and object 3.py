#create class employe with four attributes eid name salary email
class employe:
    def gyt(self):
        self.eid=input()
        self.name=input()
        self.salary=int(input())
obj=employe()
obj1=employe()
print(obj.eid,obj.name,obj.salary)
print(obj1.eid,obj1.name,obj1.salary)
#Get for taking a input and set is to display the output used in the industry standrds
class book:
    name=None
    author=None
    def getBookDetails(self):
        self.name=input("enter book name: ")
        self.author=input("enter Author name: ")
    def setBookDetails(self):
        a=self.name
        b=self.author
        print("Name: ",a,"\n","Author: ",b)
    def Display(self,name,author):
        print("name: ",name,"\n","Author: ",author)
obj=book()
obj.getBookDetails()
obj.setBookDetails()
#wap to extend the list, delete an elament, display the list with the help of class it will print
class edit:
    def __init__(self):
        self.a=
    def extend(self):
while True:
    print("- - - - - -")
    print('1. extend \n 2. delete\n3. ')

