#these functions works without maths lib
print('minimum number',min(1,2,3,4,5,6))
print('maximum number',max(1,2,3,4,5,6))
print('power of num 2 **3',pow(2,3))
# this func abs gives positive value of any number
print('absolute value of the number is ',abs(-1.25))
print('round off of this num is ',round(12.5))
#now these functions will not work without importing maths function
#nan not a number
#greatest common divisor of these numbers upto 256 arguments math.gcd(a,b,c)
#ceil and floor
#1radian = 57.2degree
#math.radian convert degree value to radians and math.degrees will convert degree to radians
#trignometric functions will use radians value as an argument
import math
a=math.radians(90)
print(" 90 degree radian value is ",a)
print("sine 90 degree is ",math.sin(a))



