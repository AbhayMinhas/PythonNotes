j=int(input("enter a number"))
i=j-1
a=1
while i>=0:
    print(" " * i , end="")
    for k in range(2*a-1):
        if k%2==0:
            print("*",end="")
        else:
            print(" ",end="")
    print()
    i-=1
    a+=1

