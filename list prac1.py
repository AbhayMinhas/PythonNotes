#creatin a list
l=[10,20,30,20.5,"batman"]
print(type(l))
'''#this will create the variable of type list
b=list()
print(type(b))
print("b",b)
a="stereo.hearts.dj"
print(a.split("."))#by default it will consider the spaces in between as a splitting element
#wap to print the list elements as per the user defined index'''
i=int(input("enter the index"))
if len(l)<=i or i<-len(l):
    print("invalid index value ")
elif i<0:
    print(l[-len(l):i+1])
else:
    print(l[:i+1])
l[0:3]=[30,40]
