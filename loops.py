#else can also be used with while loop
a=int(input("enter number "))
b=0
c=0
if a>=0:
 while b<=a:
    c=c+b
    b=b+1
if a<0:
    while b>=a:
        c=c+b
        b=b-1
print(c)
