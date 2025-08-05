class Student:
    def __init__(self,name,roll,branch):
        self.__name=name
        self._roll=roll
        self._branch=branch
    def _display(self):
        print("Name:",self.__name)
        print ("branch: ",self._branch)
class Nerd(Student):
        def __init__ (self,age,name,roll,branch):
            self.age=age
            Student.__init__(self,name,roll,branch)
        def displayDetails(self):
            print("Age",self.age,"\n","roll no:",self._roll)
            self._display()
obj=Nerd(23,"r2J",1706256,"information Technology")
obj.displayDetails()
obj._display()
