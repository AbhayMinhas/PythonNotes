
a=int(input('enter num'))
  for i in range(2,a):
    if a%i==0:
        a=False
        break
if a==False:
    print('not a prime number')
else:
    print('print it is a prime num')
