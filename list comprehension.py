#list  comprehension
# it is a complete substitute for the lambda function map() filter() and reduce()
f=["apple","banana","cherry","kiwi","mango"]
'''newlist=[]
for x in f:
    if "a" in x:
        newlist.append(x)
print(newlist)
# we can write it in simpler format with list comprehension
newlist=[x for x in f if "a" in x]
print(newlist)'''
#dictnionary comprehension
s=dict()
for i in range(1,11):
    s[i]=i*i
print(s)
#with dict comprehension
s={i:i**i for i in range(1,11)}
print(s)
#sparce matrix
'''objected oriented language 
closer to a real world object or procedural language step then step 2'''