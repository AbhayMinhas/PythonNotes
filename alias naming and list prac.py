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
del a[4]
print(a)
#remove() func
print("remove function ")
a=[1,2,3,4]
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
'''data=input("data:")
list=data.split(",")
list2=[]
for i in range(len(list1)):
    if list1[i] not in list2:
        list2.append(list[i])
print(list1)
print("after removing duplicates",list2)'''
#all() give true if all the items in the list holds a value it is not empty
a=["",2,3,"all"]
print(a)
print(all(a),"a")
#any()will return tru if any of the value in the list holds true
#enumerate() will give a number or indexing(by default) to the elemnts of the list and make number value pair
a=['a','b',"c","d"]
print(a)
print(list(enumerate(a)))
print(list(enumerate(a,3)))
#min and max

print(max([1,2,34,5]))
print(min([1,2,3]))
#sorted list
a=[10,1,2,30,4,5]
print(a)
print(sorted(a))
a=[1,2,3]
b=['a','b','c']
'''c={}
for i in range(len(a)):
   c.append([(a[i],b[i])])
print(c,"hello")'''
#any() is equivalent to 'or' and all() is equivalent to 'and
a=[1,2,3,4]
print(any(a))
print(any([0,1,2,3]))
print(all(a))
a=[0,1,2,3]
print(all(a),"a")
a=[1,2,3,'ab']
print(all(a))
a=[1,2,3,4,'']
print(all(a))
#wap to print odd elements in a list
