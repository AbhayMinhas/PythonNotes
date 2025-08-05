s="good morning"
print("z" not in s)
#wap to print first three letters of a string three times
a=input("enter string")
n=int(input("enter number"))
if len(a)<n or n<0:
    print("number ki value sahi daal bhai!!")
else:
    print("dekhle output:",a[:n])
#delete function >> del a > it will dealocate it from the memory >> if we print a deleted string it will give error
a="this is a i String "
print(a.capitalize())
print(a.upper())
print(a.lower())
print(a.title())
print(a.swapcase())
print(a.split())
print(a.split("i"))
print(a.center(20,"%"))
print(a.replace("is","zyz"))
print(a.count("i"))
l1=["www","google","co","in"]
l2="yahoo"
c="."
print(c.join(l1))
print(c.join(l2))
c="hello"
d="ABC"
print(c.isupper())
print(d.islower())
print(d.isupper())
print(c.islower())
print(c.isalpha())
d="ABC23ab"
print(d.isalnum())
d="123"
print("is digit",d.isdigit())
d="   "
print(d.isspace())

#/t is for tab will add 4 spaces
print("hello\tworld")
#below print will print\n with the str
print("hello\\nworld","r")
#use of function repr repr() or r or R
print(repr('pp\n\n\npp'))
str1="big data"
str2="hadoop"
if len(str1)<len(str2):
    print(str1+str2+str1)
elif len(str1)>len(str2):
    print(str2+str1+str2)
else:
    print("same")
a="hello world"
print(a.startswith("h"))
print(a.find("wo"))
import string
print(string.punctuation)
print(string.hexdigits)
print(string.digits)
print(string.ascii_letters)
print(string.printable)
print(string.capwords("hello world"))
print(string.octdigits)
punctuation=string.punctuation
result=""
str="list][0!@// lajis4904fj"
for i in str:
    if i not in punctuation:
        result=result+i
print("set of punc",punctuation)
print("result",result)
