#three type of control flow statements
'''selection statement : if else  '''
'''to calculte elec bill
1-100=1.5
101-200=2.5
201-300=3.5
300 above=4'''
n=float(input("enter unit"))
if 1<=n<=100:
    print (n*1.5)
elif 100<n<=200:
    print((n-100)*2.5+100*1.5)
elif 200<n<=300:
    print((n-200)*3.5+100*(1.5+2.5))
elif n>300:
    print(100*(1.5+2.5+3.5)+(n-300)*4)
