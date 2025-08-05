a=int(input('enter num'))
for i in range (1,a):
  b=True
  for j in range(2,i):
    if i%j==0:
        b=False
        break
  if b==True:
    print(i)
