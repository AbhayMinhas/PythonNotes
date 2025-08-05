a=[1,2,3]
b=a#b is the alias of list a , b is pointing towards the same list
print(a)
print(b)
print(a is b)
print(b is a)
a[2]=30
print(a)
print(b)
# cloning is the process  of creating  another list from an original,seperate memory will be allocated
a=[1,2,3,4]
b=a[:]
print(a)
print(a is b)
a=[1,2,3,4]
b=list(a)
print(a is b)
a[0]=20
print(a)
print(b)
a=[1,2,3,4]
b=a.copy()
print(a is b)
#wap to find that the first and last element of two lists are same or not
#delete func del()
a=["red","yellow",1,2,3,4]
print(a)
del(a[4])
print(a)
del a[3]
print(a)
#remove() func
a=[1,2,3,4]
print(a)
a.remove(1)
print(a)
#pop(index)
a=[1,2,3,4]
element=a.pop()
print(element)
print(a)
element=a.pop(1)
print(a)
#clear() removin the elements but the memory is still allocated
a.clear()
print(a)
#wap to remove all the duplicate elements in the list
data=input("data:")
list=data.split(",")
list2=[]
for i in range(len(list1)):
    if list1[i] not in list2:
        list2.append(list[i])
print(list1)
print("after removing duplicates",list2)
