'''class student:
    def __init__(self,n,a,e):#this __init__ mehtod get automatically called
        self.name=n
        self.age=a
        self.email=e

stud1=student("ABC",12,"abc@gmail.com")
print("stud1 details:",stud1.name,stud1.age,stud1.email)'''
#for __init__ self is for newly created object and for simple method it is 5t
#
# object whose metod was called
class student:
    name = None#class variables or  data members or class attributes
    age=None
    phoneNumber = None
    email = None
    def getStudentDetails(self):
        self.name = input("Enter name :")
        self.age = int(input("Enter age in interger : "))
        self.phoneNumber = int(input("Enter Phone Number : "))
        self.email = input("Enter E--mail id : ")
    def setStudentDetails(self):
        a = self.name
        b = self.age
        c = self.phoneNumber
        d = self.email
        print("Name : ", a,"\n","age : ",b,"\n","phone number :" ,c,"\n","Email : ",d,sep="")
obj1 = student()#'student()' is the constructor of the class student
obj1.getStudentDetails()
obj1.setStudentDetails()


