# regular expression can be said as pattern matching
#meta character are the characters which will help you in pattern matching
import re #re is for regular expression
str1="hellop this is ython"
x=re.search("He.*on$",str1)
print(x)
str1="Hellop this is ython"
b=re.search("\s",str1)
print(b.start())# where the space is starting # it will consider multiple spaces consequtively as one space only
b=re.search("\s",str1)
print(b.end())#where the space is ending
#nptel(lpu concession in exam as well) swyam course era

if x:
    print("Match found"
          "")

