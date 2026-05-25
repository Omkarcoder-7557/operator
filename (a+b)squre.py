a=float(input("enter the first number:"))
b=float(input("enter the second number:"))
#logic
ab_s=(a+b)*(a+b)
ab_s1=(a+b)**2
ab_s3=a*a+2*a*b+b*b
# showing
print("*"*50)
print("the value of a is {}".format(a))
print("the value of b is {}".format(b))
print("squre by first logic{}".format(ab_s))
print("squre by second logic{}".format(ab_s1))
print("squre by third logic{}".format(ab_s3))
print("*"*50)