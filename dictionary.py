#dict is collection of unordered key value pair
dict1={"one":1,"two":2}
print(dict1)
print(dict1["one"])
print(type(dict1))# don,t know why but sir said don't use zero as a key
print(dict1.get("apr"))#give non if the key do  not exist
print(dict1.get("two"))
a={"1":"one","2":"two"}
print(a.get("1"))
a['1']="xyz"
print(a)
d=dict([("one",1),("two",2)])#yeh bhi dekho
print(d)
#delete function
del d["two"]
print(d)
#zip() function used along with a tuple or a list , it is used to make a dict form a tuple or a list
#repetition of a task till a particular condition
a=[1,5,3,4]
print(zip(a))#give the memory location and ALSO ZIP FUNCTION CONVERT THE GIVEN ELEMENTS TO A TUPLE
print(a)
b=["a",'b','c',"d"]
d=dict(zip(a,b))#CONVERTIONG THE TUPLE PAIRS CREATED BY ZIP TO A DICTIONARY
print(d)#if number of elements for key value is not equal then it will leave the extra elements
print(sorted(d))#will display the sorted keys only
print(sorted(d.items()))#will display key value pair with the keys as sorted element
print(d.items())
#wap a program to print a dict from user defined 2 list , if length of the list is not equal then print length should be equal
a=input("data1:")
b=input("data2:")
l1=a.split(",")
l2=b.split(",")
d1={}
if (len(l1)==len(l2)):
    for i in range(len(l1)):
        d1[l1[i]]=l2[i]
print(sorted(d1.items()))#DICT.ITEMS IS A METHOD
#membership operator WILL CONSIDER THE
#all and any() function
# DICT.get(x,0) will return 0 instead of none if there is no value present
